# Bản nháp exit ticket — Đào Duy Hiếu, nhóm 03098

Bạn hãy kiểm tra, điều chỉnh theo hiểu biết của mình và tự gửi qua kênh coach thông báo.

1. **Phân biệt lỗi nhãn với lỗi mô hình:** Kiểm tra điểm LiDAR và tính liên tục của hộp nhãn qua các frame, sau đó đối chiếu dự đoán v1 và v2 trên cùng frame. Nếu hộp nhãn không bám vật thể hoặc nhảy bất thường, cần nghi ngờ nhãn; nếu hộp nhãn bám vật thể có đủ điểm, v1 phát hiện được nhưng v2 bỏ sót, đó là bằng chứng để xem xét lỗi v2. Cần kiểm tra thêm che khuất và đồng bộ trước khi kết luận.

2. **Vì sao dùng episode:** Các frame lỗi liên tiếp trên cùng track có thể do cùng một sự kiện; đếm mỗi frame sẽ làm sự kiện dài có ảnh hưởng lớn hơn. Ví dụ `01-miss-L1174-7` trong kết quả nhóm bao gồm 5 frame (7–11), nhưng được tính là 1 episode. Hai cách đếm trả lời hai câu hỏi khác nhau: số frame bị ảnh hưởng và số sự kiện cần điều tra.

3. **Kết luận còn chưa chắc chắn:** Chưa thể quy bao nhiêu trong mức giảm recall 3,60 điểm phần trăm cho từng nguyên nhân MDL/LBL/SNS/PRC, vì mẫu 40 episode ưu tiên một số loại lỗi. Cần so sánh v1 và v2 trên cùng hộp nhãn, frame và toàn bộ dữ liệu, sau đó kiểm tra nguyên nhân cho các trường hợp thay đổi kết quả khớp.
