"""CVAT Pre-Close QC Guard — Nhóm 03098 (Lab Ngày 28, Phần nâng cao B).

Quét tự động 5 sequence trên gói dữ liệu thực hành bằng 5 quy tắc kiểm định nhãn/dữ liệu
trước khi đóng job CVAT, đồng thời kiểm tra tuần tự tệp fixes.csv theo đúng giao thức
error_triage.html. Chỉ dùng Python chuẩn, numpy và evalkit.
"""
from __future__ import annotations

import argparse
import base64
import csv
import json
import math
import re
import sys
import time
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from evalkit.core import SEQS, _track_rows, find_pack, iou_bev, load_seq, match_boxes, wrap

SPLIT_ID_BASE = 30000
MAX_FIX = 30
OPS = ("delete_label", "set_size", "set_yaw", "set_class", "merge", "split")


def _is_num(val: str) -> bool:
    s = str(val).strip()
    if not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?", s):
        return False
    return math.isfinite(float(s))


def _is_int(val: str) -> bool:
    s = str(val).strip()
    return bool(re.fullmatch(r"[+-]?\d+(?:\.0+)?", s))


def _to_int(val: str) -> int:
    return int(float(str(val).strip()))


def detect_sector_dropouts(pack_root: Path, seq_name: str) -> tuple[dict[int, list[int]], list[tuple[int, int]]]:
    """Phát hiện khung hình bị mất cung phương vị LiDAR (12 cung × 30°)."""
    bev_path = pack_root / seq_name / "bev_points.json"
    if not bev_path.is_file():
        return {}, []
    data = json.loads(bev_path.read_text(encoding="utf-8"))
    scale = float(data["scale_m"])
    frames = data["frames"]
    counts = np.zeros((len(frames), 12), int)
    for f, b64 in enumerate(frames):
        raw = base64.b64decode(b64)
        arr = np.frombuffer(raw, dtype="<i2").reshape(-1, 2).astype(float) * scale
        if len(arr) == 0:
            continue
        ang = (np.degrees(np.arctan2(arr[:, 1], arr[:, 0])) + 360.0) % 360.0
        for b in range(12):
            counts[f, b] = int(((ang >= b * 30) & (ang < (b + 1) * 30)).sum())
    med = np.median(counts, axis=0)
    by_frame: dict[int, list[int]] = {}
    for f in range(len(frames)):
        empty = [b for b in range(12) if counts[f, b] <= 5 and med[b] >= 30]
        if len(empty) >= 2:
            by_frame[f] = empty
    spans: list[tuple[int, int]] = []
    for f in sorted(by_frame):
        if spans and f == spans[-1][1] + 1:
            spans[-1] = (spans[-1][0], f)
        else:
            spans.append((f, f))
    return by_frame, spans


def detect_frame_shifts(seq: dict) -> list[dict]:
    """So khớp nhãn tại frame f với dự đoán ở f-1, f, f+1 để phát hiện lệch frame (PRC)."""
    L, P = seq["labels"], seq["preds"]
    shifted = []
    for f in range(seq["n_frames"]):
        li = np.flatnonzero(L["frame"] == f)
        if not len(li):
            continue
        pi0 = np.flatnonzero(P["frame"] == f)
        m0 = len(match_boxes(L["box"][li], P["box"][pi0], 0.3)) if len(pi0) else 0
        best_df, best_m = 0, m0
        for df in (-1, 1):
            if 0 <= f + df < seq["n_frames"]:
                pi = np.flatnonzero(P["frame"] == f + df)
                m = len(match_boxes(L["box"][li], P["box"][pi], 0.3)) if len(pi) else 0
                if m > best_m + 3:
                    best_df, best_m = df, m
        if best_df != 0:
            shifted.append({"frame": f, "df": best_df, "m0": m0, "m_shift": best_m, "n_gt": len(li)})
    return shifted


def scan_sequence(pack_root: Path, seq_name: str) -> dict:
    """Chạy 5 bước kiểm định QC trên một sequence."""
    seq = load_seq(seq_name, pack=pack_root, v1=False)
    L = seq["labels"]
    lt = _track_rows(L)
    drop_by_frame, drop_spans = detect_sector_dropouts(pack_root, seq_name)
    shifts = detect_frame_shifts(seq)
    shift_frames = {s["frame"] for s in shifts}

    # 1. Track nhãn ảo 0 điểm nằm ngoài vùng mất cung và ngoài đoạn lệch frame
    ghosts = []
    # 2. Nhãn trùng lặp cùng frame (BEV IoU >= 0.7)
    duplicates = []
    # 3. Nhảy kích thước trong track (cls=1, tỉ lệ > 1.3 trên >= 2 trục)
    size_drifts = []
    # 4. Nhầm class so với kích thước vật lý (cls=2 nhưng kích thước xe con l < 4.6 và h < 1.65)
    class_outliers = []
    # 5. Đảo hướng ~180° giữa 2 frame liên tiếp trên track cls=1..3 đủ điểm LiDAR (>= 20 điểm)
    yaw_flips = []

    for f in range(seq["n_frames"]):
        li = np.flatnonzero(L["frame"] == f)
        for i in range(len(li)):
            for j in range(i + 1, len(li)):
                v = iou_bev(L["box"][li[i]], L["box"][li[j]])
                if v >= 0.7:
                    duplicates.append({
                        "frame": f,
                        "t1": int(L["id"][li[i]]),
                        "t2": int(L["id"][li[j]]),
                        "iou": round(float(v), 3),
                    })

    for tid, rows in lt.items():
        fs = [int(L["frame"][r]) for r in rows]
        pts = [seq["support"][("label", int(L["frame"][r]), tid)][0] for r in rows]
        # Ghost check
        if len(rows) >= 3 and all(p == 0 for p in pts):
            outside = True
            for r, f in zip(rows, fs):
                if f in shift_frames:
                    outside = False
                    break
                if f in drop_by_frame:
                    b = int(((math.degrees(math.atan2(L["box"][r][1], L["box"][r][0])) + 360.0) % 360.0) // 30)
                    if b in drop_by_frame[f]:
                        outside = False
                        break
            if outside:
                ghosts.append({"track": tid, "f0": fs[0], "f1": fs[-1], "n_frames": len(rows)})

        # Size drift check on cls=1
        lwh = L["box"][rows, 3:6]
        if len(rows) >= 3 and int(L["cls"][rows[0]]) == 1:
            ratios = lwh.max(0) / np.maximum(lwh.min(0), 1e-3)
            if int((ratios > 1.25).sum()) >= 2 and float(ratios.max()) > 1.32:
                size_drifts.append({
                    "track": tid,
                    "n_frames": len(rows),
                    "min_lwh": [round(float(x), 2) for x in lwh.min(0)],
                    "max_lwh": [round(float(x), 2) for x in lwh.max(0)],
                })

        # Class-dimension outlier: labeled cls=2 across track, median l < 4.6 and h < 1.65
        if len(rows) >= 3 and all(int(L["cls"][r]) == 2 for r in rows):
            med_lwh = np.median(lwh, axis=0)
            if med_lwh[0] < 4.6 and med_lwh[2] < 1.65:
                class_outliers.append({
                    "track": tid,
                    "n_frames": len(rows),
                    "med_lwh": [round(float(x), 2) for x in med_lwh],
                })

        # Mid-track 180 deg yaw flip on cls=1..3 with LiDAR support
        if len(rows) >= 4 and int(L["cls"][rows[0]]) in (1, 2, 3) and max(pts) >= 20:
            ys = [float(L["box"][r, 6]) for r in rows]
            flips = [
                (fs[k], fs[k + 1], round(abs(math.degrees(float(wrap(ys[k + 1] - ys[k])))), 1))
                for k in range(len(ys) - 1)
                if abs(math.degrees(float(wrap(ys[k + 1] - ys[k])))) > 150.0
            ]
            if flips:
                yaw_flips.append({"track": tid, "cls": int(L["cls"][rows[0]]), "flips": flips})

    return {
        "seq": seq_name,
        "n_boxes": int(len(L["id"])),
        "n_tracks": len(lt),
        "sector_dropouts": drop_spans,
        "frame_shifts": shifts,
        "ghost_tracks": ghosts,
        "duplicate_pairs": duplicates,
        "size_drifts": size_drifts,
        "class_outliers": class_outliers,
        "yaw_flips": yaw_flips,
    }


def validate_fixes(csv_path: Path, pack_root: Path) -> dict:
    """Kiểm tra fixes.csv tuần tự từ trên xuống theo đúng logic error_triage.html."""
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return {"ok": False, "n_rows": 0, "errors": [(0, ["tệp CSV rỗng"])]}
    headers = [h.strip() for h in rows[0]]
    if not {"op", "seq", "track", "a1"} <= set(headers):
        return {"ok": False, "n_rows": 0, "errors": [(0, ["thiếu tiêu đề op,seq,track,a1"])]}

    seq_tracks: dict[str, dict[int, list[int]]] = {}
    seq_nframes: dict[str, int] = {}
    for s in SEQS:
        seq = load_seq(s, pack=pack_root, v1=False)
        L = seq["labels"]
        seq_nframes[s] = seq["n_frames"]
        seq_tracks[s] = {
            tid: sorted({int(L["frame"][r]) for r in rlist})
            for tid, rlist in _track_rows(L).items()
        }

    data_rows = [r for r in rows[1:] if any(cell.strip() for cell in r)]
    results = []
    for idx, fields in enumerate(data_rows):
        row_no = idx + 1
        rec = {headers[i]: (fields[i].strip() if i < len(fields) else "") for i in range(len(headers))}
        if idx >= MAX_FIX:
            results.append((row_no, rec, ["vượt 30 dòng, không chấm"]))
            continue
        op = rec.get("op", "")
        seq_name = f"sequence_{int(rec['seq']):02d}" if _is_int(rec.get("seq", "")) else rec.get("seq", "")
        if op not in OPS:
            results.append((row_no, rec, [f"op không hợp lệ: {op}"]))
            continue
        if seq_name not in seq_tracks:
            results.append((row_no, rec, [f"sequence không hợp lệ: {seq_name}"]))
            continue
        if not _is_int(rec.get("track", "")):
            results.append((row_no, rec, ["track phải là số nguyên"]))
            continue
        tracks = seq_tracks[seq_name]
        n_frames = seq_nframes[seq_name]
        track = _to_int(rec["track"])
        if track not in tracks:
            results.append((row_no, rec, [f"không có track nhãn {track} trong {seq_name} ở bước #{row_no}"]))
            continue
        frames = tracks[track]
        a = [rec.get(f"a{k}", "") for k in range(1, 5)]
        in_range = lambda v: _is_int(v) and 0 <= _to_int(v) < n_frames
        errs: list[str] = []

        if op == "delete_label":
            end = a[1] or a[0]
            if not in_range(a[0]) or not in_range(end):
                errs.append(f"frame phải là số nguyên 0–{n_frames - 1}")
            elif _to_int(end) < _to_int(a[0]):
                errs.append("frame đến < frame từ")
            elif not any(_to_int(a[0]) <= f <= _to_int(end) for f in frames):
                errs.append("track không có dòng nào trong khoảng này")
            if not errs:
                s_f, e_f = _to_int(a[0]), _to_int(end)
                rem = [f for f in frames if f < s_f or f > e_f]
                if rem:
                    tracks[track] = rem
                else:
                    del tracks[track]
        elif op == "set_size":
            if not all(_is_num(v) and 0 < float(v) <= 25 for v in a[:3]):
                errs.append("l, w, h phải > 0 và <= 25 m")
        elif op == "set_yaw":
            if not in_range(a[0]):
                errs.append(f"frame phải là số nguyên 0–{n_frames - 1}")
            elif _to_int(a[0]) not in frames:
                errs.append(f"track không có hộp ở frame {a[0]}")
            if not _is_num(a[1]) or abs(float(a[1])) > 2 * math.pi:
                errs.append("yaw phải trong khoảng ±2π radian")
        elif op == "set_class":
            if not _is_int(a[0]) or not (1 <= _to_int(a[0]) <= 5):
                errs.append("class phải trong 1..5")
        elif op == "merge":
            if not _is_int(a[0]):
                errs.append("a1 phải là ID nguyên của track gộp vào")
            else:
                other = _to_int(a[0])
                if other == track:
                    errs.append("hai track trùng nhau")
                elif other not in tracks:
                    errs.append(f"không có track nhãn {other} để gộp")
                elif set(tracks[other]) & set(frames):
                    errs.append("hai track có chung frame, không gộp được")
                else:
                    tracks[track] = sorted(set(frames) | set(tracks[other]))
                    del tracks[other]
        elif op == "split":
            if not in_range(a[0]):
                errs.append(f"frame phải là số nguyên 0–{n_frames - 1}")
            else:
                sf = _to_int(a[0])
                if not any(f < sf for f in frames) or not any(f >= sf for f in frames):
                    errs.append("điểm tách phải nằm giữa track")
                else:
                    new_id = SPLIT_ID_BASE + idx + 1
                    tracks[track] = [f for f in frames if f < sf]
                    tracks[new_id] = sorted(set(tracks.get(new_id, [])) | {f for f in frames if f >= sf})

        results.append((row_no, rec, errs))

    bad = [(rno, errs) for rno, _, errs in results if errs]
    return {
        "ok": len(bad) == 0 and len(data_rows) <= MAX_FIX,
        "n_rows": len(data_rows),
        "n_valid": len(data_rows) - len(bad),
        "errors": bad,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="CVAT Pre-Close QC Guard — Nhóm 03098")
    ap.add_argument("--seq", default="all", help="all hoặc sequence_01..sequence_05")
    ap.add_argument("--pack", help="Đường dẫn student_pack/ (tùy chọn)")
    ap.add_argument("--validate-fixes", metavar="CSV", help="Kiểm tra tuần tự tệp fixes.csv")
    ap.add_argument("--json", action="store_true", help="Xuất kết quả JSON")
    args = ap.parse_args(argv)

    t0 = time.perf_counter()
    pack_root = find_pack(args.pack)
    seqs = SEQS if args.seq == "all" else [args.seq if args.seq.startswith("sequence_") else f"sequence_{int(args.seq):02d}"]

    scans = [scan_sequence(pack_root, s) for s in seqs]
    fix_res = validate_fixes(Path(args.validate_fixes), pack_root) if args.validate_fixes else None
    elapsed = time.perf_counter() - t0

    if args.json:
        print(json.dumps({"elapsed_s": round(elapsed, 3), "scans": scans, "fixes": fix_res}, indent=2, ensure_ascii=False))
        return 0 if (fix_res is None or fix_res["ok"]) else 1

    tot_boxes = sum(x["n_boxes"] for x in scans)
    tot_tracks = sum(x["n_tracks"] for x in scans)
    print(f"CVAT Pre-Close QC Guard · Quét {len(scans)} sequence ({tot_boxes} hộp nhãn, {tot_tracks} track) trong {elapsed:.3f}s")
    print(f"{'Sequence':<12}{'Hộp':>6}{'Mất cung(SNS)':>15}{'Lệch f(PRC)':>13}{'Nhãn ảo':>9}{'Trùng IoU':>11}{'Nhảy sz':>9}{'Nhầm cls':>10}{'Đảo yaw':>9}")
    for x in scans:
        drop_n = sum(b - a + 1 for a, b in x["sector_dropouts"])
        print(
            f"{x['seq']:<12}{x['n_boxes']:>6}{drop_n:>15}{len(x['frame_shifts']):>13}"
            f"{len(x['ghost_tracks']):>9}{len(x['duplicate_pairs']):>11}"
            f"{len(x['size_drifts']):>9}{len(x['class_outliers']):>10}{len(x['yaw_flips']):>9}"
        )
    if fix_res is not None:
        status = "HỢP LỆ" if fix_res["ok"] else "CÓ LỖI"
        print(f"\nKiểm fixes.csv: {fix_res['n_valid']}/{fix_res['n_rows']} dòng hợp lệ ({status}).")
        for rno, errs in fix_res["errors"]:
            print(f"  - Dòng #{rno}: {'; '.join(errs)}")
        return 0 if fix_res["ok"] else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
