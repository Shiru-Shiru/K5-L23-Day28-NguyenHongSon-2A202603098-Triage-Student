# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603098
- **Họ và tên:** Nguyễn Hồng Sơn
- **Mã nhóm và vai trò:** 03098 · P1 — Trưởng đánh giá

## Việc đã thực hiện

- Xác nhận gói dữ liệu gồm 5 sequence bằng `python check_setup.py`.
- Chạy T2 cho v1 và v2 với BEV IoU 0,3; đối chiếu recall, precision, IDSW và Frag với số công bố.
- Kiểm tra độ nhạy ở IoU 0,5 và kiểm tra chẩn đoán `--consecutive-idsw`.
- Chạy T3 theo khoảng cách, class, số điểm LiDAR, vị trí trong sequence và gần khoảng đứt dữ liệu.
- Tính recall có trọng số theo class, dùng trọng số 1 cho class 1–3 và 2 cho class 4–5.
- Chuẩn bị nội dung Slide 2–3 ở cuối báo cáo để P4 ghép vào bản trình bày.

Kết quả chi tiết: [`ket-qua/metrics_repro.md`](../../ket-qua/metrics_repro.md) và [`ket-qua/slices.md`](../../ket-qua/slices.md).

## Kiểm chứng và điều đã học

Ở IoU 0,3, recall gộp giảm từ **5683/6816 = 83,38%** ở v1 xuống **5438/6816 = 79,78%** ở v2; IDSW tăng 49 → 94 và Frag tăng 207 → 225. Kết quả vẫn giữ cùng xu hướng khi đổi IoU sang 0,5.

Recall có trọng số là **7231/8658 = 83,52%** ở v1 và **6762/8658 = 78,10%** ở v2. Trọng số làm mức giảm v1 → v2 thành 5,42 điểm phần trăm, lớn hơn recall thường 3,60 điểm phần trăm vì class 5 giảm từ 84,48% xuống 44,25%.

Lát có recall thấp nhất là hộp có dưới 8 điểm LiDAR: 8,22% ở v1 và 8,00% ở v2. Tuy nhiên, lát class 5 mới là lát tạo khác biệt lớn nhất giữa hai phiên bản. Vì vậy không nên quy toàn bộ suy giảm cho một nguyên nhân duy nhất; cần đối chiếu episode và bằng chứng số trong T4.

## Nội dung Slide 2 — Suy giảm recall

**Tiêu đề:** V2 giảm recall và tăng lỗi theo dõi

- Recall gộp: v1 **83,38% (5683/6816)** → v2 **79,78% (5438/6816)**, giảm **3,60 điểm %**.
- Precision: **96,83% → 95,86%**, giảm **0,97 điểm %**.
- IDSW: **49 → 94**; Frag: **207 → 225**.
- Sequence 03 thấp nhất: **75,24% → 71,43%**.
- Kết luận: v2 có suy giảm recall và ổn định track kém hơn; kết luận không phụ thuộc riêng vào ngưỡng IoU 0,3.

## Nội dung Slide 3 — Recall trọng số và các lát rủi ro

**Tiêu đề:** Suy giảm tập trung ở class 5 và hộp ít điểm LiDAR

- Chọn trọng số: class 1–3 = **1**, class 4–5 = **2**.
- Recall trọng số: v1 **83,52% (7231/8658)** → v2 **78,10% (6762/8658)**, giảm **5,42 điểm %**.
- Class 5: **84,48% → 44,25%**, giảm **40,23 điểm %**.
- Dưới 8 điểm LiDAR: **8,22% → 8,00%**; từ 8 điểm trở lên: **94,64% → 90,54%**.
- Ưu tiên: điều tra class 5, các track ít điểm LiDAR và lát 10–20 m; không kết luận nguyên nhân gốc nếu chưa đối chiếu T4.
