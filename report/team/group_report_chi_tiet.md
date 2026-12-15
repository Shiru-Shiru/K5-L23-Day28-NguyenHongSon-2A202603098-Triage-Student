# Phụ lục chi tiết báo cáo gửi đội mô hình — Nhóm 03098

Chỉ ghi số tổng hợp và tóm tắt kỹ thuật; không dán ảnh chụp BEV/bản đồ nhiệt hay dữ liệu thô từng hộp của gói thực hành.

## Kết luận ngắn (2 câu)

Ở giao thức BEV IoU ≥ 0,3, mô hình `v2` giảm **3,60 điểm %** recall (**83,38% → 79,78%**) và tăng gần gấp đôi IDSW (**49 → 94**, Frag **207 → 225**) so với `v1`. Phân loại mẫu 40/40 episode cho thấy suy giảm và lỗi phát hiện có **17/40 (`MDL`)** ca thoái lui riêng của `v2` và **14/40 (`SNS`)** ca thiếu/mất cung LiDAR, bác bỏ kết luận quy toàn bộ nguyên nhân cho nhãn (**6/40 `LBL`**, **3/40 `PRC`**).

## Suy giảm recall và phân loại nguyên nhân

Recall gộp `v1` = **83,38% (5683/6816)**, `v2` = **79,78% (5438/6816)**. Chênh lệch = **−3,60 điểm %** (Precision: **96,83% → 95,86%**, −0,97 điểm %; IDSW: **49 → 94**; Frag: **207 → 225**).

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số | Tỷ trọng trong mẫu 40 | Dạng biểu hiện chính đã kiểm chứng |
| --- | ---: | ---: | ---: | --- |
| **MDL** (Mô hình) | 17 | 40 | 42,5% | Đảo ID giữa xe song song (`IoU=0`), co chiều dài `cls 3` còn ~62%, lật yaw 180° `cls 4`, nhầm `cls 1→2`, FP 0 điểm |
| **SNS** (Cảm biến) | 14 | 40 | 35,0% | Mất cung LiDAR 120° tại `seq01/03/04/05` (0 điểm suốt 3–11 frame), vật ở xa hoặc bị che (`<8` điểm) |
| **LBL** (Nhãn) | 6 | 40 | 15,0% | Nhãn trùng cùng frame (IoU 0,88–0,96), tráo ID 2 track song song, nhãn ảo 0 điểm ngoài vùng mù |
| **PRC** (Quy trình) | 3 | 40 | 7,5% | Lệch `+1` frame ở `sequence_03` (`f=22–30`) ngay sau `gap=21` trên cả `v1` và `v2` |

**Giới hạn suy luận:** Chưa đủ chứng cứ để quy trực tiếp phần chênh lệch recall `v1 → v2` (−3,60 điểm %) cho từng nguyên nhân chỉ từ bảng đếm mẫu `v2`, vì `sample40.json` ưu tiên tối đa 24 episode `id/cls/yaw/size` và `miss/fp` dài ≥ 3 frame (không chọn ngẫu nhiên theo phân phối hộp nhãn của `v1` và `v2`). Để phân tách định lượng phần giảm recall, cần so khớp từng cặp hộp nhãn–dự đoán giữa `v1` và `v2` trên toàn bộ 6.816 hộp theo từng lát (`class`, vùng mất cung, đoạn lệch frame).

## Căn cứ sửa nhãn

Tệp `ket-qua/fixes.csv` đề xuất **30 thao tác** (kiểm chứng tuần tự bằng `cvat_qc_guard.py`: **30/30 hợp lệ**), chỉ sửa khi có bằng chứng điểm LiDAR và động học từ `ego.json`, tuyệt đối không sửa theo dự đoán `v2`:
- **Dòng #1–#8 (`delete_label`, 8 thao tác):** Xóa 8 track nhãn ảo `0` điểm LiDAR (40 hộp) nằm ngoài mọi vùng mất cung và ngoài đoạn lệch frame (`seq01`: `1174`, `1414`; `seq04`: `1201`, `1347`, `1365`; `seq05`: `1215`, `1223`, `1582`).
- **Dòng #9–#14 (`set_size`, 6 thao tác):** Chuẩn hóa kích thước 6 track `cls=1` bị phình `>1,3×` so với độ trải đám mây LiDAR trong hộp (`seq01`: `1111`, `1294`; `seq04`: `1348`, `1351`; `seq05`: `1305`, `1420`).
- **Dòng #15–#17 (`set_class`, 3 thao tác):** Đưa 3 track xe con (`l=4,19–4,44 m`, `h=1,40–1,58 m`, 58–466 điểm) từ `cls=2` về `cls=1` (`seq01`: `1116`, `1196`; `seq05`: `1199`).
- **Dòng #18–#22 (`delete_label`, 5 thao tác):** Xóa phần hộp trùng lặp cùng frame có BEV IoU `0,88–0,97` (`seq01`: `1350`, `1385`, `1434`; `seq03`: `1144`; `seq05`: `1490`).
- **Dòng #23–#27 (`merge`/`split`, 5 thao tác):** Nối track gãy `seq01` `1225+1233` và tách–ghép trả đúng 2 quỹ đạo song song bị tráo ID tại `f=33` của `seq05` (`1423`, `1427`, dùng ID mới `30024`/`30025`).
- **Dòng #28–#30 (`set_yaw`, 3 thao tác):** Sửa 3 frame lật hướng `180°` của `seq05` `1426` (`f=32–34`, từ `~+90°` về `-1,571 rad` theo vector vận tốc).
- *Lưu ý minh bạch:* Ở mốc `110′` (tag `fixes-d28`), P3 mới nộp bản 0 thao tác vì chưa đủ thời gian chốt bằng chứng; bản 30 thao tác bổ sung này kèm căn cứ để báo cáo đội mô hình/coach xem xét ở hồ sơ cuối (`nop-d28`). Lỗi lệch `+1` frame ở `sequence_03` (`f=22–30`, `PRC`) không sửa bằng 6 lệnh nhãn mà chuyển vào khuyến nghị pipeline.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** — Thoái lui đa tác vụ của `v2` | Recall `cls 5` rơi **84,48% → 44,25%** (−40,23 điểm %); chiều dài `cls 3` co còn **~62%**; `cls 4` lật yaw **180°**; IDSW tăng **49 → 94** ngay trên các xe tách biệt (`IoU=0`); sinh **19** track FP `0` điểm (score `0,33–0,49`). | Huấn luyện/hiệu chỉnh lại nhánh `cls 5`, hồi quy kích thước `cls 3`, hướng `cls 4`, lọc ngưỡng score và thuật toán liên kết track của `v2`. | **P0** |
| 2 | **PRC** — Lệch `+1` frame sau khoảng đứt | `sequence_03` `f=22–30` ngay sau `gap=21`: khớp `df=0` tụt còn **0–20%**, khớp `df=+1` đạt **83–100%** trên cả `v1` và `v2` (chiếm `3/3` ca `PRC` trong mẫu 40). | Kiểm tra pipeline đồng bộ timestamp nhãn–LiDAR tại các biên `ego=null` trước khi đo/huấn luyện. | **P0** |
| 3 | **SNS** — Mất cung LiDAR & thiếu điểm | **888** hộp `<8` điểm chỉ đạt recall **8,00%** (so với **90,54%** khi `≥8` điểm); `4/5` sequence có vùng mất cung **120°** (`13–15` frame/seq) gây `14/40` ca trong mẫu. | Tách chỉ số đánh giá vùng mù cảm biến khỏi KPI mô hình; rà soát phần cứng/đồng bộ gói quét LiDAR. | **P1** |
| 4 | **LBL** — Lỗi nhãn cục bộ | `6/40` ca mẫu và quét toàn gói ghi nhận **8** track nhãn ảo, **31** cặp trùng IoU `≥0,70`, **6** track phình kích thước, **3** track nhầm `cls`, tráo ID và lật yaw. | Áp dụng 30 thao tác `fixes.csv` và tích hợp kiểm định tự động trước khi đóng job CVAT (`cvat_qc_guard.py`). | **P1** |

## Recall có trọng số theo class

Chọn trọng số dương ưu tiên **nhóm dễ tổn thương (VRU)**: `cls 1–3 = 1` (ô tô con, tải/van, xe buýt), `cls 4–5 = 2` (xe hai bánh và người đi bộ vì rủi ro an toàn cao nhất). Dùng cùng bộ trọng số cho cả `v1` và `v2`:

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số | So với recall thường |
| --- | ---: | ---: | ---: | --- |
| `v1` | 7.231 | 8.658 | **83,52%** | +0,14 điểm % (83,38%) |
| `v2` | 6.762 | 8.658 | **78,10%** | −1,68 điểm % (79,78%) |

Khi gắn trọng số `2` cho `cls 4–5`, mức suy giảm `v1 → v2` nới rộng từ **−3,60 điểm %** thành **−5,42 điểm %** do recall `cls 5` sụt **40,23 điểm %** (`441/522 → 231/522`). **Báo cáo IDSW riêng:** số lần đổi ID tăng từ **49** (`v1`) lên **94** (`v2`), tức tăng **+45 lần (+91,8%)**; với `--consecutive-idsw` là **27 → 51**; Frag tăng **207 → 225**.

## Quyết định: **Rework** mô hình `v2` & pipeline `sequence_03` — chi tiết tại [`ket-qua/decision.md`](../../ket-qua/decision.md)

**Điều kiện mở khóa phát hành:** (1) `v2` khôi phục recall `cls 5 ≥ 80%`, kích thước `cls 3` và hướng `cls 4` không thoái lui, IDSW không vượt `v1` (`≤ 49`); (2) xử lý lệch frame `sequence_03` `f=22–30`; (3) cập nhật và tái đo sau khi áp dụng các sửa nhãn có bằng chứng LiDAR. *(Kiểm chứng công cụ AI: mọi phân loại và thao tác đã được kiểm lại trực tiếp bằng script đối chiếu `student_pack/` trên `evalkit` và `cvat_qc_guard.py`.)*
