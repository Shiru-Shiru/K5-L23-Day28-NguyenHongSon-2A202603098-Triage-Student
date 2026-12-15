# Báo cáo gửi đội mô hình — Nhóm 03098

**Kết luận:** Với BEV IoU ≥ 0,3, recall v2 giảm **3,60 điểm phần trăm**, từ **83,38% (5683/6816)** xuống **79,78% (5438/6816)**; IDSW tăng **49 → 94**. Đề xuất **Rework** v2 và kiểm tra đồng bộ dữ liệu; các giả thuyết nguyên nhân cần được xác minh thêm.

## Số liệu và phân loại

Precision giảm từ **96,83% (5683/5869)** xuống **95,86% (5438/5673)**; Frag tăng **207 → 225**. Class 5 có recall **84,48% (441/522) → 44,25% (231/522)**; hộp có dưới 8 điểm LiDAR chỉ đạt **8,22% (73/888) → 8,00% (71/888)**. Mẫu 40 episode v2 được phân loại: **MDL 17/40**, **SNS 14/40**, **LBL 6/40**, **PRC 3/40**.

Mẫu ưu tiên lỗi cấu trúc và các miss/fp kéo dài, nên tỷ lệ trên không đại diện cho toàn bộ lỗi và không đủ để quy định lượng phần giảm recall cho từng nguyên nhân. Cần so sánh trên cùng hộp nhãn và frame của cả hai phiên bản.

## Recall có trọng số theo class

Chọn trọng số **1** cho class 1–3 và **2** cho class 4–5, nhằm nhấn mạnh nhóm dễ bị tổn thương; dùng cùng trọng số và cách khớp cho hai bản. Recall trọng số **v1 = 7231/8658 = 83,52%**, **v2 = 6762/8658 = 78,10%**; mức giảm **5,42 điểm phần trăm**, so với **3,60 điểm phần trăm** ở recall thường. IDSW báo riêng là **49 → 94 lần**.

## Phát hiện và hành động ưu tiên

| Giả thuyết | Bằng chứng tổng hợp | Hành động |
|---|---|---|
| Mô hình | Class 5 giảm 40,23 điểm %; IDSW tăng 45 lần. | **P0:** điều tra class 5 và liên kết track. |
| Quy trình | 3/40 episode được gán PRC; có dấu hiệu lệch frame ở sequence 03. | **P0:** kiểm tra timestamp quanh khoảng đứt. |
| Cảm biến | 888 hộp dưới 8 điểm có recall v2 8,00%; 14/40 episode được gán SNS. | **P1:** rà vùng thiếu điểm và báo cáo riêng lát này. |
| Nhãn | 6/40 episode được gán LBL; đề xuất 30 thao tác sửa. | **P1:** rà từng sửa đổi theo LiDAR và xác nhận với coach. |

**Căn cứ sửa nhãn:** Bản đề xuất gồm 13 thao tác xóa nhãn, 6 sửa kích thước, 3 sửa class, 5 tách/gộp và 3 sửa hướng; công cụ kiểm tra tuần tự báo 30/30 dòng hợp lệ về quy tắc. Bằng chứng từng nhóm thao tác nằm trong [phụ lục chi tiết](group_report_chi_tiet.md). Tại tag `fixes-d28`, `fixes.csv` chỉ có tiêu đề; 30 thao tác là bản bổ sung sau mốc, cần coach xác nhận cách xử lý.

**Điều kiện xét lại phát hành:** khôi phục recall class 5 ≥ 80%, IDSW ≤ 49, kiểm tra đồng bộ sequence 03 và đo lại sau khi các sửa nhãn được chấp thuận. Chi tiết quyết định: [`decision.md`](../../ket-qua/decision.md). AI được dùng hỗ trợ tổng hợp; nhóm cần tự đối chiếu kết quả và bằng chứng theo quy định của coach.
