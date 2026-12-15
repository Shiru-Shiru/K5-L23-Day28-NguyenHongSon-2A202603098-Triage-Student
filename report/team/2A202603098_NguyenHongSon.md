# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603098
- **Họ và tên:** Nguyễn Hồng Sơn
- **Mã nhóm và vai trò:** 03098 · P2 — Trưởng phân loại

## Việc đã thực hiện

**Phần việc được phân công:** Phụ trách T4, quản lý mẫu 40 episode và kết quả phân loại nguyên nhân gốc; bảo đảm mỗi episode có bằng chứng bằng số. Sản phẩm phụ trách là [`ket-qua/sample40.json`](../../ket-qua/sample40.json) và [`ket-qua/triage.json`](../../ket-qua/triage.json).

**Tình trạng thực hiện theo hồ sơ nhóm:** P4 đã hỗ trợ hoàn thiện cả phần `#1–#20`, phần `#21–#40` và gộp kết quả 40/40 episode. Báo cáo này ghi nhận kết quả chung của phần T4; hồ sơ hiện có chưa xác nhận cụ thể các episode do P2 trực tiếp phân loại hoặc phản biện chéo. Phần đóng góp trực tiếp cần được Nguyễn Hồng Sơn đối chiếu trước khi nộp.

Kết quả T4 được tổng hợp trong [báo cáo nhóm](group_report.md), phục vụ nội dung Slide 4 và [quyết định của nhóm](../../ket-qua/decision.md).

## Kiểm chứng và điều đã học

**Kết quả kiểm tra hồ sơ:** `triage.json` có 40 mục, gồm 40 mã episode duy nhất và khớp toàn bộ danh sách trong `sample40.json` của nhóm `03098`. Cả 40 mục có bằng chứng chứa số. Các nguyên nhân đã gán đều thuộc bốn mã quy định:

| Nguyên nhân | Số episode / tổng mẫu | Tỷ lệ trong mẫu |
| --- | ---: | ---: |
| MDL — Mô hình | 17/40 | 42,5% |
| LBL — Nhãn | 6/40 | 15,0% |
| SNS — Cảm biến | 14/40 | 35,0% |
| PRC — Quy trình | 3/40 | 7,5% |

**Cách kiểm:** Đọc hai tệp JSON, kiểm số lượng và tính duy nhất của mã episode, so sánh hai tập mã, kiểm mã nguyên nhân và sự hiện diện của chữ số trong trường `evidence`. Các kiểm tra này xác nhận tính đầy đủ và định dạng; độ đúng của nguyên nhân phải được đánh giá bằng bằng chứng LiDAR, tính liên tục theo thời gian và đối chiếu v1/v2.

**Bài học rút ra từ kết quả nhóm:** Loại lỗi quan sát được như `miss`, `fp` hoặc `id` không đồng nghĩa với nguyên nhân gốc. Một episode bỏ sót có thể liên quan đến mô hình, nhãn, thiếu điểm LiDAR hoặc lệch đồng bộ. Vì vậy cần xem nhiều frame và các phép đo liên quan trước khi kết luận; nếu còn hai giả thuyết phù hợp thì nêu phép đo có thể phân biệt chúng.

**Giới hạn suy luận:** Mẫu 40 episode ưu tiên một số loại lỗi và các lỗi kéo dài. Tỷ lệ 17/40 MDL không có nghĩa MDL gây ra 42,5% mức giảm recall. Recall gộp của nhóm giảm từ 83,38% (5683/6816) xuống 79,78% (5438/6816), tương đương 3,60 điểm phần trăm; muốn phân bổ phần giảm này theo nguyên nhân cần so sánh trên cùng hộp nhãn và frame của hai phiên bản, đồng thời xử lý thiên lệch chọn mẫu.
