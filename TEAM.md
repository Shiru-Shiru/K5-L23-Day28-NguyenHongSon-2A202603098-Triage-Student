# Thành viên và phân công · Day 28 (Nhóm 4 người)

- **Tên nhóm:** `<Điền tên nhóm>`
- **Mã nhóm dùng cho `evalkit` và `error_triage.html`:** `<Điền MA_NHOM: 2–24 ký tự IN HOA không dấu, số, - hoặc _>` *(chốt ở phút 10 và giữ cố định đến lúc nộp)*

## 1. Danh sách thành viên và phần việc chính

| Mã | Họ và tên | MSSV | Vai trò | Dẫn chặng | Phần việc & tệp sở hữu riêng (tránh conflict Git) |
| --- | --- | --- | --- | --- | --- |
| **P1** | `<Họ và tên P1>` | `<MSSV>` | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`; giữ `ket-qua/metrics_repro.md`, `ket-qua/slices.md` (mọi tỉ lệ có tử số/mẫu số); tính **Recall có trọng số theo class (8đ)** gửi P4; làm T4 `#33–#40`; kiểm chéo số liệu báo cáo; viết `report/team/<MSSV_P1>_<HoTen>.md`. *(Bonus: code `src/tinh-nang/`)* |
| **P2** | `<Họ và tên P2>` | `<MSSV>` | Trưởng phân loại | T4 (45–90′) | Chạy `evalkit --sample MA_NHOM`; giữ `ket-qua/sample40.json` và `ket-qua/triage.json`; làm T4 `#1–#12`; đặt chuẩn `evidence` có số; gộp 4 file `triage_*.json`, giải quyết xung đột và nộp mốc 90′; kiểm chéo `fixes.csv` của P3; viết `report/team/<MSSV_P2>_<HoTen>.md`. |
| **P3** | `<Họ và tên P3>` | `<MSSV>` | Trưởng sửa nhãn **kiêm Điều phối** | T5 (90–110′) & cả buổi | Giữ `TEAM.md` và `ket-qua/fixes.csv` (≤ 30 thao tác có căn cứ LiDAR, không sửa theo v2) + gửi bảng căn cứ cho P4; làm T4 `#13–#22`; soi Heatmap tìm sớm lỗi `LBL` cấp track; giữ giờ, kiểm NDA VinFast, kiểm quyền đọc Coach, rà `git diff --cached --name-only`, push tag `fixes-d28` (110′) & `nop-d28` (135′); viết `report/team/<MSSV_P3>_<HoTen>.md`. *(Bonus: `ket-qua/cvat_features.md`)* |
| **P4** | `<Họ và tên P4>` | `<MSSV>` | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md` (1 trang), `ket-qua/decision.md`, `ket-qua/present.pdf` (5 slide, hoặc 6 slide nếu làm nâng cao); làm T4 `#23–#32`; dựng sẵn khung báo cáo & slide, điền dần số liệu từ P1/P2/P3; điều phối kịch bản trình bày 6′; viết `report/team/<MSSV_P4>_<HoTen>.md`. |

## 2. Phân chia mẫu 40 episode (T4) & Phản biện chéo

Cả 4 máy nhập cùng `MA_NHOM` trong `error_triage.html` (danh sách 40 episode được sinh cố định theo thứ tự `#1–#40`). Mỗi người xuất file `triage_pX.json` gửi P2 nhập gộp (chức năng **Nhập `triage.json`** tự động merge và báo xung đột).

| Thành viên | Episode tự phân loại (tổng 40) | Phản biện chéo (5 ep/người) | Hạn gửi file JSON cho P2 |
| --- | --- | --- | --- |
| **P1** | `#33–#40` (8 episode, làm sau phút 55) | `#1–#5` (của P2) | Phút 75 (phản biện xong phút 85) |
| **P2** | `#1–#12` (12 episode, làm từ phút 10) | `#13–#17` (của P3) | Gộp dần từ phút 55; chốt 40/40 lúc **phút 90** |
| **P3** | `#13–#22` (10 episode, làm từ phút 10) | `#23–#27` (của P4) | Phút 55 (phản biện xong phút 65) |
| **P4** | `#23–#32` (10 episode, làm từ phút 10) | `#33–#37` (của P1) | Phút 55 (phản biện xong phút 85) |

## 3. Điểm đồng bộ & Phụ thuộc (Ai cần đợi ai?)

| Mốc | Ai đợi ai? | Đầu vào cần bàn giao |
| --- | --- | --- |
| **Phút 10** *(Sync #1)* | Cả 4 người chốt chung 1 lần | Chốt `MA_NHOM` trong `TEAM.md` và chạy `python check_setup.py` ra `"Sẵn sàng."` → sau đó 4 người chạy độc lập hoàn toàn. |
| **Phút 45–55** *(Sync nhẹ)* | P2, P3, P4 nhận từ **P1** | P1 gửi `metrics_repro.md`, `slices.md` (vùng nóng gap/class/LiDAR để rà ca phân vân T4) và bảng **Recall có trọng số theo class** cho P4 điền sớm vào báo cáo & Slide 2–3. |
| **Phút 82–90** *(Mốc nộp T4)* | **P2** đợi **P1, P3, P4** | Nhận đủ `triage_p1/p3/p4.json` + kết quả phản biện chéo → P2 chốt 40/40 (`triage.json` + `sample40.json`), gửi bảng đếm nguyên nhân cho P4 và danh sách ca `LBL` cho P3. |
| **Phút 90–110** *(Mốc cứng `fixes-d28`)* | **P3** đợi **P2** (chốt `LBL` từ T4) | Chỉ **P3** ghép và validate bảng cuối `fixes.csv` (vì giao diện ghi đè khi import và kiểm tuần tự từ trên xuống); P2 rà chéo chống lỗi sửa theo v2 → P3 push tag **`fixes-d28`** trước phút 110 và gửi bảng căn cứ LiDAR cho P4. |
| **Phút 110–130** *(Hoàn thiện T6)* | **P4** đợi **P3** (phần căn cứ sửa nhãn) | P4 ghép mục Căn cứ sửa nhãn vào `group_report.md`, chốt `decision.md` và xuất `present.pdf` trước phút 128. |
| **Phút 130–135** *(Mốc cứng `nop-d28`)* | **P3** đợi **P1, P2, P4** | Đủ hồ sơ T1–T6 + 4 tệp báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` → P3 kiểm `git diff --cached --name-only` và push tag **`nop-d28`** + `git push origin HEAD`. |

## 4. Lịch chạy song song 180 phút

| Khung giờ | P1 (Đánh giá) | P2 (Phân loại) | P3 (Sửa nhãn + Điều phối) | P4 (Báo cáo) |
| --- | --- | --- | --- | --- |
| **0–10′** | Clone, giải nén `student_pack/`, chạy `check_setup.py` | Chạy `--sample MA_NHOM` tạo `sample40.json` | Chốt `MA_NHOM`, điền `TEAM.md`, kiểm quyền đọc Coach | Clone, `check_setup.py`, mở `error_triage.html` |
| **10–30′** | Chạy T2 → xong `metrics_repro.md` | Làm T4 `#1–#12` | Làm T4 `#13–#22` (note ca `LBL`) | Làm T4 `#23–#32` |
| **30–45′** | Chạy T3 → xong `slices.md` | Tiếp T4 `#1–#12` | Xong `#13–#22`; soi Heatmap quét sớm lỗi `LBL` cấp track | Xong `#23–#32`; dựng khung báo cáo + Slide 1 |
| **45–55′** | Gửi T2–T3 cho nhóm; tính **Recall trọng số (8đ)** gửi P4 | Rà `#1–#12` theo `slices.md` | Rà `#13–#22` → xuất `triage_p3.json` gửi P2 | Rà `#23–#32` → xuất `triage_p4.json` gửi P2 |
| **55–75′** | Làm T4 `#33–#40` → xuất `triage_p1.json` gửi P2 | Phản biện `#13–#17`; gộp dần file P3 + P4 | Phản biện `#23–#27`; gom ứng viên `fixes.csv` (ưu tiên thao tác cấp track) | Điền T2, T3, Recall trọng số vào `group_report.md` & Slide 2–3 |
| **75–90′** | Phản biện `#1–#5` | Gộp file P1, xử lý xung đột, kiểm 40/40 → **nộp T4 (90′)** | Lọc top ≤ 30 dòng `fixes.csv` + căn cứ LiDAR | Phản biện `#33–#37`; nháp `decision.md` |
| **90–110′** | Viết báo cáo cá nhân; rà số liệu nháp của P4 *(hoặc bonus)* | Kiểm chéo `fixes.csv` của P3; viết báo cáo cá nhân | Hoàn thiện, validate 0 lỗi `fixes.csv`, **push tag `fixes-d28`** + gửi căn cứ cho P4 | Nhận bảng đếm T4 → viết Phát hiện, giới hạn suy luận, Slide 4, chốt `decision.md` |
| **110–135′** | Chốt báo cáo cá nhân; tập phần nói Slide 2–3 | Chốt báo cáo cá nhân; tập phần nói Slide 4 | Viết báo cáo cá nhân; kiểm `git diff --cached --name-only`, **push tag `nop-d28`** | Chèn căn cứ sửa nhãn → chốt `group_report.md` (1 trang), Slide 5, xuất `present.pdf` |
| **135–180′** | Trình bày Slide 2–3 + chất vấn + Exit ticket | Trình bày Slide 4 + chất vấn + Exit ticket | Mở trực tiếp `error_triage.html` khi cần minh họa + Exit ticket | Trình bày Slide 1 & 5 + chất vấn + Exit ticket |

## 5. Quy tắc bắt buộc trong buổi

- **Bảo mật VinFast:** Không commit `student_pack/`, không chụp ảnh BEV/Heatmap vào slide, báo cáo hay chat; không tải gói hay số liệu từng hộp lên công cụ AI bên ngoài.
- **T4 (`triage.json`):** Mọi `evidence` bắt buộc có ≥ 1 con số; không gán hàng loạt theo loại lỗi.
- **T5 (`fixes.csv`):** Chỉ sửa theo bằng chứng LiDAR; tuyệt đối không sửa nhãn cho khớp dự đoán v2; ưu tiên lệnh cấp track (`set_class`, `set_size`, `merge`, `split`, `delete_label` dải frame).
- **Cá nhân:** Từng thành viên sao chép [mẫu báo cáo cá nhân](templates/individual_report.md) thành `report/team/<MSSV>_<HoTen>.md`, làm exit ticket ở phút 175–180 và tự nộp link repo nhóm lên LMS.
