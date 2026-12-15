# Báo cáo cá nhân · Day 28

- **MSSV:** `202603319`
- **Họ và tên:** Phạm Vũ Tùng Dương
- **Mã nhóm và vai trò:** `03098` · P4 — Trưởng báo cáo (kiêm hỗ trợ hoàn thiện phần còn thiếu của nhóm)

## Việc đã thực hiện

- **Phân loại mẫu 40 episode (`T4`, [`ket-qua/triage.json`](../../ket-qua/triage.json)):** Chấm hoàn chỉnh phần được giao (`#21–#40`) và hỗ trợ hoàn tất luôn phần còn thiếu (`#1–#20`), gộp đủ **40/40** episode theo [`ket-qua/sample40.json`](../../ket-qua/sample40.json) với bằng chứng có số liệu rõ ràng: **17 MDL, 14 SNS, 6 LBL, 3 PRC**.
- **Rà soát và bổ sung sửa nhãn (`T5`, [`ket-qua/fixes.csv`](../../ket-qua/fixes.csv)):** Đối chiếu toàn bộ 5 sequence với đám mây điểm LiDAR, `support.csv` và `ego.json` (không khớp theo dự đoán `v2`) để hoàn thiện **30/30** thao tác hợp lệ (xóa 8 track nhãn ảo `0` điểm, chuẩn hóa 6 track phình kích thước, sửa 3 track sai class, xóa 5 đoạn nhãn trùng IoU `≥0,88`, `merge` 1 track gãy, `split`+`merge` cặp tráo ID `1423/1427` và chỉnh yaw 3 frame của `1426`).
- **Tổng hợp báo cáo, quyết định và slide (`T6`, [`report/team/group_report.md`](group_report.md), [`ket-qua/decision.md`](../../ket-qua/decision.md), [`ket-qua/present.pdf`](../../ket-qua/present.pdf)):** Lắp ghép số liệu `T2`/`T3` và recall trọng số từ P1, kết quả `T4`/`T5` và chốt quyết định **Rework** cho mô hình `v2` & pipeline `sequence_03`, **Rework chọn lọc** bộ nhãn và **Hold** vùng mất cung cảm biến; dựng bộ **6 slide** trình bày không chứa ảnh nhạy cảm.
- **Phần nâng cao (`+10` điểm, [`ket-qua/cvat_features.md`](../../ket-qua/cvat_features.md), [`src/tinh-nang/cvat_qc_guard.py`](../../src/tinh-nang/cvat_qc_guard.py)):** Thiết kế 5 tính năng CVAT gắn với lỗi thực tế của nhóm và hiện thực hóa công cụ CLI **CVAT Pre-Close QC Guard** quét 5 sequence + kiểm tra tuần tự `fixes.csv`.

## Kiểm chứng và điều đã học

- **Cách kiểm chứng (kèm xác minh gợi ý AI theo quy định):** Toàn bộ số liệu tổng hợp được đối chiếu lại trực tiếp trên máy cục bộ bằng `python3 -m evalkit --metrics all [--v1]`, kiểm tra chênh lệch khung `df ∈ {-1, 0, +1}`, quét phân bố 12 cung phương vị `30°` trên `bev_points.json`, và chạy `python3 src/tinh-nang/cvat_qc_guard.py --validate-fixes ket-qua/fixes.csv` (quét `6.816` hộp / `1.763` track trong `1,266 s`, xác nhận `30/30` dòng sửa nhãn hợp lệ).
- **Kết quả chính:** Recall `v1 → v2` giảm từ **83,38% (5683/6816)** xuống **79,78% (5438/6816)** (−3,60 điểm %), recall trọng số (`cls 1–3 = 1, cls 4–5 = 2`) giảm sâu hơn từ **83,52% (7231/8658)** xuống **78,10% (6762/8658)** (−5,42 điểm %) do `cls 5` tụt **40,23 điểm %** (`84,48% → 44,25%`), còn IDSW tăng từ **49** lên **94**.
- **Điều đã học:** Không thể dựa vào 1 con số recall gộp hay cảm quan bản đồ nhiệt để đổ lỗi cho nhãn. Phải phân tầng theo bằng chứng số: tách rõ **vùng mất cung LiDAR 120°** (`SNS`, 0 điểm đồng loạt ở `4/5` sequence), **lệch `+1` frame sau khoảng đứt** ở `sequence_03` `f=22–30` (`PRC`, xảy ra giống hệt trên `v1` và `v2`), **thoái lui riêng của `v2`** (`MDL`, như co chiều dài `cls 3` còn ~62%, lật hướng `cls 4`, rớt `cls 5`) và **lỗi nhãn thật sự** (`LBL`) trước khi đề xuất sửa nhãn hay ra quyết định phát hành.
