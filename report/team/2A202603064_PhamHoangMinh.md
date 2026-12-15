# Báo cáo cá nhân · Day 28

- MSSV: 2A202603064
- Họ và tên: Phạm Hoàng Minh
- Mã nhóm: 03098
- Vai trò: P3 – Trưởng sửa nhãn kiêm Điều phối

## Việc đã thực hiện

- Rà soát kết quả evalkit v2 trên cả 5 sequence để xác định khu vực cần ưu tiên kiểm tra.
- Kết hợp episode từ evalkit, thông tin support và BEV LiDAR để sàng lọc các ứng viên lỗi nhãn.
- Kiểm tra các trường hợp bất thường về kích thước và hướng cuboid.
- Đối chiếu biến thiên kích thước, yaw, số điểm LiDAR và khoảng cách qua các frame liên tiếp.
- Không tự động sửa nhãn theo dự đoán v2; không đưa trường hợp thiếu bằng chứng vào danh sách fixes.
- Thực hiện rà soát trạng thái Git và xác định các tệp thuộc phạm vi công việc P3.

## Kiểm chứng và điều đã học

Evalkit v2 trên toàn bộ 5 sequence ghi nhận:
- TP: 5.438
- GT: 6.816
- Prediction: 5.673
- Recall: 79,78%
- Precision: 95,86%

Đây là kết quả đối sánh prediction với ground truth tại IoU 0.3, không phải tỷ lệ lỗi nhãn.

Một số trường hợp đã được kiểm tra:
- Sequence 01, track 1182: frame 15 có chiều dài box giảm nhưng point cloud chỉ tập trung ở một vùng; chưa đủ căn cứ kết luận box sai.
- Sequence 02, track 1112: kích thước thay đổi khi khoảng cách tăng và số điểm giảm; không đủ căn cứ sửa.
- Sequence 03, track 1297: có biến thiên kích thước ở một số frame nhưng chưa xác định được lỗi nhãn.
- Sequence 05, track 1227: yaw thay đổi mạnh tại frame 17 nhưng có thể liên quan quy ước hướng; chưa đủ bằng chứng sửa.

Bài học: biến thiên kích thước, yaw hoặc mật độ point cloud không tự động đồng nghĩa với lỗi annotation. Cần đối chiếu hình học đối tượng, phân bố điểm và tính liên tục qua nhiều frame trước khi tạo thao tác sửa.

## Kết luận

Không xác nhận thao tác sửa nhãn nào trong các trường hợp đã rà soát. Ưu tiên tính chính xác và khả năng chứng minh của từng thao tác hơn số lượng fixes. Không sửa nhãn chỉ để khớp với prediction v2.
