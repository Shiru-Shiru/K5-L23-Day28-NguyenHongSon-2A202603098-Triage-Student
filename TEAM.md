# Thành viên và phân công · Day 28 (Nhóm 4 người — Chia độc lập kiểu lắp Lego)

- **Tên nhóm:** `03098` *(cập nhật tên đầy đủ nếu cần)*
- **P1 chính thức:** **Đào Duy Hiếu — 2A202603235** *(Trưởng đánh giá)*
- **Mã nhóm dùng cho `evalkit` và `error_triage.html`:** **`03098`** *(cố định suốt buổi — lệnh lấy mẫu: `python -m evalkit --sample 03098`)*

## 1. Danh sách thành viên và 4 trụ cột chạy độc lập

Nguyên tắc: **100 phút đầu (phút 10 → 110) 4 người chạy song song hoàn toàn, không ngồi đợi nhau.** Ai làm trụ nào tự viết sẵn đoạn báo cáo + slide của trụ đó; phút 110–125 chỉ lắp 4 mảnh lại thành bộ hồ sơ thống nhất.

| Mã | Họ và tên | MSSV | Vai trò | Trụ cột độc lập & tệp sở hữu riêng (tránh conflict Git) | Mảnh báo cáo & Slide tự viết sẵn |
| --- | --- | --- | --- | --- | --- |
| **P1** | `<Họ và tên P1>` | `<MSSV>` | Trưởng đánh giá | **Full Số liệu (35đ):** Chạy trọn T2 (`ket-qua/metrics_repro.md` — 12đ), T3 (`ket-qua/slices.md` — 15đ), **Recall có trọng số theo class (8đ)**; viết `report/team/<MSSV_P1>_<HoTen>.md`. *(Dư giờ sau 70′: kiểm v1 giúp P2/P4 hoặc code bonus `src/tinh-nang/` +6đ)* | Mục *Suy giảm recall* + *Recall trọng số* + **Slide 2 & Slide 3** |
| **P2** | `<Họ và tên P2>` | `<MSSV>` | Trưởng phân loại | **T4 Nửa đầu (`#1–#20`) + Gộp T4 (30đ cùng P4):** Chạy `python -m evalkit --sample 03098` tạo `ket-qua/sample40.json`; chấm `#1–#20` từ phút 10; phản biện chéo với P4 (75–85′); gộp `triage_p4.json` → nộp `ket-qua/triage.json` + `sample40.json` lúc **phút 90**; viết `report/team/<MSSV_P2>_<HoTen>.md`. | Bảng đếm `MDL/LBL/SNS/PRC` + Mục *Phát hiện & Giới hạn suy luận* + **Slide 4** |
| **P3** | `<Họ và tên P3>` | `<MSSV>` | Trưởng sửa nhãn **kiêm Điều phối** | **Full T5 (15đ) + Điều phối Git:** Giữ `TEAM.md`; từ phút 10 tự soi Heatmap (Thẻ 2) + `evalkit` + BEV LiDAR trên cả 5 sequence tìm top **≤ 30 lỗi nhãn rõ nhất** (ưu tiên lệnh cấp track, không sửa theo v2) → `ket-qua/fixes.csv`, **push tag `fixes-d28` (110′)**; giữ giờ, kiểm NDA, quyền đọc Coach, **push tag `nop-d28` (135′)**; viết `report/team/<MSSV_P3>_<HoTen>.md`. *(Bonus: `ket-qua/cvat_features.md` +4đ)* | Mục *Căn cứ sửa nhãn* (dán thẳng vào `group_report.md`) |
| **P4** | `<Họ và tên P4>` | `<MSSV>` | Trưởng báo cáo | **T4 Nửa sau (`#21–#40`) + Lắp ghép T6 (12đ):** Từ phút 10 chấm `#21–#40`; phản biện chéo với P2 (75–85′) → gửi `triage_p4.json` cho P2 lúc 85′; từ 85′ dựng sẵn khung và lắp 4 mảnh thành `report/team/group_report.md` (1 trang), `ket-qua/decision.md`, `ket-qua/present.pdf` (5 slide); viết `report/team/<MSSV_P4>_<HoTen>.md`. | **Slide 1**, **Slide 5**, lắp bản cuối `group_report.md`, `decision.md`, `present.pdf` |

## 2. Phân chia mẫu 40 episode (T4) — Mã nhóm `03098`

Cả P2 và P4 nhập đúng mã **`03098`** vào `error_triage.html` để lấy đúng cùng danh sách 40 episode `#1–#40`.

| Thành viên | Episode tự phân loại | Phản biện chéo (phút 75–85) | Hạn bàn giao |
| --- | --- | --- | --- |
| **P2** | **`#1–#20`** (20 episode, ~3,5′/ep) | Kiểm 5–10 ep khó trong `#21–#40` của P4 | Gộp 2 file & nộp `triage.json` + `sample40.json` lúc **phút 90** |
| **P4** | **`#21–#40`** (20 episode, ~3,5′/ep) | Kiểm 5–10 ep khó trong `#1–#20` của P2 | Xuất `triage_p4.json` gửi P2 lúc **phút 85** |

*(Ghi chú: P1 rảnh từ phút 70 có thể hỗ trợ tra nhanh bản v1 bằng `evalkit --episodes ... --v1` cho các ca phân vân `MDL` vs `PRC` của P2/P4.)*

## 3. Điểm chạm tối thiểu (Chỉ 2 mốc ghép ngắn)

- **Phút 0–10 *(10 giây đồng bộ)*:** Xác nhận mã nhóm **`03098`**, chạy `python check_setup.py` ra `"Sẵn sàng."` trên cả 4 máy → **tách 4 luồng chạy độc lập 100% đến phút 110**.
- **Phút 85 *(chỉ P2 & P4, ~5 phút)*:** P4 gửi `triage_p4.json` cho P2 bấm **Nhập `triage.json`** (tự động merge) để nộp mốc phút 90. *(P2 tiện tay gửi list mã track `LBL` cho P3 lướt thêm 3 phút nếu có ca lớn.)*
- **Phút 110–125 *(15 phút lắp Lego)*:** Sau khi P3 push tag **`fixes-d28`** lúc phút 110, P4 dán đủ 4 mảnh của P1/P2/P3/P4 vào `group_report.md` + `present.pdf`, cả nhóm chốt 1 quyết định thống nhất (**Release / Hold / Rework**) vào `decision.md` & Slide 5.
- **Phút 130–135 *(gom nộp cuối)*:** Cả 4 người đẩy xong `report/team/<MSSV>_<HoTen>.md` → P3 kiểm `git diff --cached --name-only` và push tag **`nop-d28`** + `git push origin HEAD`.

## 4. Lịch chạy song song 180 phút (0 phút ngồi chờ)

| Khung giờ | P1 (Full Số liệu) | P2 (T4 `#1–#20` + Gộp T4) | P3 (Full T5 + Điều phối Git) | P4 (T4 `#21–#40` + Lắp T6) |
| --- | --- | --- | --- | --- |
| **0–10′** | Clone, giải nén `student_pack/`, chạy `check_setup.py` | Chạy `python -m evalkit --sample 03098` tạo `sample40.json` | Hoàn thiện `TEAM.md`, cấp quyền Read cho Coach | Clone, `check_setup.py`, mở `error_triage.html` mã `03098` |
| **10–30′** | Chạy T2 → xong `ket-qua/metrics_repro.md` | Chấm T4 `#1–#10` | Soi Heatmap + `evalkit` quét lỗi `LBL` cấp track toàn 5 seq | Chấm T4 `#21–#30` |
| **30–50′** | Chạy T3 → xong `ket-qua/slices.md` | Chấm T4 `#11–#16` | Chọn ứng viên `fixes.csv`, đo kiểm đám mây điểm LiDAR từng track | Chấm T4 `#31–#36` |
| **50–75′** | Tính **Recall trọng số (8đ)**; tự viết đoạn báo cáo + **Slide 2 & 3** gửi P4 | Chấm xong `#17–#20` | Nhập dần top ≤ 30 dòng vào Thẻ 4 `error_triage.html` + ghi sẵn *Căn cứ sửa nhãn* | Chấm xong `#37–#40` |
| **75–90′**<br>*(Mốc 90′)* | Viết báo cáo cá nhân; hỗ trợ tra v1 ca khó *(hoặc code bonus `src/tinh-nang/`)* | Phản biện chéo P4 (75–85′); gộp `triage_p4.json` → **nộp T4 (40/40) phút 90** | Rà chéo & hoàn thiện bảng `fixes.csv` (ưu tiên `set_class`, `set_size`, `merge`, `split`, `delete_label`) | Phản biện chéo P2 (75–85′) → **gửi `triage_p4.json` phút 85**; dựng khung `group_report.md` & **Slide 1** |
| **90–110′**<br>*(Mốc cứng #1)* | Tiếp tục bonus hoặc rà chéo số liệu của P4 | Viết bảng đếm T4, *Phát hiện & Giới hạn*, **Slide 4** gửi P4; viết báo cáo cá nhân | Đối chiếu nhanh ca `LBL` từ T4 (nếu có), validate 0 lỗi → xuất `fixes.csv`, **push tag `fixes-d28` (110′)** + gửi *Căn cứ sửa nhãn* cho P4 | Dán trước mảnh P1 (Slide 2–3) & P2 (Slide 4) vào `group_report.md` & slide; nháp `decision.md` |
| **110–135′**<br>*(Mốc cứng #2)* | Chốt báo cáo cá nhân; tập phần nói Slide 2–3 | Chốt báo cáo cá nhân; tập phần nói Slide 4 | Viết báo cáo cá nhân *(bonus `cvat_features.md`)*; phút 130 kiểm `git diff --cached --name-only`, **push tag `nop-d28` + `HEAD`** | Phút 110–125 dán mảnh P3, chốt `decision.md`, **Slide 5**, xuất `present.pdf` (1 trang báo cáo, 5 slide); viết báo cáo cá nhân |
| **135–180′** | Trình bày Slide 2–3 + chất vấn + Exit ticket | Trình bày Slide 4 + chất vấn + Exit ticket | Mở trực tiếp `error_triage.html` nếu cần minh họa + Exit ticket | Trình bày Slide 1 & 5 + chất vấn + Exit ticket |

## 5. Quy tắc bắt buộc trong buổi

- **Bảo mật VinFast:** Không commit `student_pack/`, không chụp ảnh BEV/Heatmap vào slide, báo cáo hay chat; không tải gói hay số liệu từng hộp lên công cụ AI bên ngoài.
- **T4 (`triage.json`):** Mọi `evidence` bắt buộc có ≥ 1 con số + lập luận; không gán hàng loạt theo loại lỗi.
- **T5 (`fixes.csv`):** Chỉ sửa theo bằng chứng LiDAR; tuyệt đối không sửa nhãn cho khớp dự đoán v2; chỉ P3 nhập/validate/xuất bản cuối (vì Thẻ 4 ghi đè khi import và kiểm tuần tự từ trên xuống).
- **Cá nhân:** Từng thành viên sao chép [mẫu báo cáo cá nhân](templates/individual_report.md) thành `report/team/<MSSV>_<HoTen>.md`, làm exit ticket ở phút 175–180 và tự nộp link repo nhóm lên LMS.
