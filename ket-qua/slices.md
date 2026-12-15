# Các lát — Nhóm 03098

Mọi lát dùng cùng tập hộp nhãn cho v1 và v2, cùng ngưỡng BEV IoU 0,3 và cùng cách ghép. Tử số là số hộp nhãn được khớp (`lab_match >= 0`), mẫu số là tổng số hộp nhãn trong lát.

## Khoảng cách, vị trí và khoảng đứt dữ liệu

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
|---|---|---:|---:|---|
| Khoảng cách 0–10 m | `hypot(label.x, label.y) < 10` | 92,31% (492/533) | 91,18% (486/533) | V2 giảm 1,13 điểm %, vẫn là lát tốt nhất |
| Khoảng cách 10–20 m | `10 <= hypot(x,y) < 20` | 89,15% (1044/1171) | 80,79% (946/1171) | V2 giảm 8,37 điểm %, lát làm lộ suy giảm rõ |
| Khoảng cách từ 20 m | `hypot(x,y) >= 20` | 81,12% (4147/5112) | 78,36% (4006/5112) | Mẫu lớn, đóng góp nhiều vào recall gộp |
| Đầu sequence | frame trong 1/3 đầu của sequence | 88,00% (2427/2758) | 83,76% (2310/2758) | V2 giảm 4,24 điểm % |
| Giữa sequence | frame trong 1/3 giữa | 83,16% (1808/2174) | 79,21% (1722/2174) | V2 giảm 3,96 điểm % |
| Cuối sequence | frame trong 1/3 cuối | 76,86% (1448/1884) | 74,63% (1406/1884) | Thấp nhất ở cả hai bản |
| Gần khoảng đứt dữ liệu | trong vòng 2 frame quanh một gap ego | 88,46% (1127/1274) | 84,77% (1080/1274) | Không cho thấy gap là nguyên nhân duy nhất |

## Số điểm LiDAR và class

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
|---|---|---:|---:|---|
| Ít điểm LiDAR | `src=label`, `n_points < 8` | 8,22% (73/888) | 8,00% (71/888) | Cực thấp ở cả hai bản; vấn đề cảm biến/độ quan sát nổi bật |
| Đủ điểm LiDAR | `src=label`, `n_points >= 8` | 94,64% (5610/5928) | 90,54% (5367/5928) | V2 giảm 4,10 điểm % |
| Class 1 | `cls == 1` | 82,84% (3808/4597) | 82,38% (3787/4597) | Giảm nhẹ |
| Class 2 | `cls == 2` | 90,99% (202/222) | 90,99% (202/222) | Không đổi |
| Class 3 | `cls == 3` | 80,65% (125/155) | 80,65% (125/155) | Không đổi |
| Class 4 | `cls == 4` | 83,86% (1107/1320) | 82,80% (1093/1320) | Giảm 1,06 điểm % |
| Class 5 | `cls == 5` | 84,48% (441/522) | 44,25% (231/522) | Suy giảm lớn nhất, tác động mạnh đến recall trọng số |

Tất cả 6816 dòng hộp nhãn đều có số điểm LiDAR (`support_missing_label_rows = 0`), nên hai lát theo số điểm không bị thiếu mẫu. Class 5 là lát thay đổi bức tranh rõ nhất: recall v2 thấp hơn v1 40,23 điểm phần trăm. Lát khoảng cách 10–20 m cũng giảm mạnh 8,37 điểm phần trăm.

## Phân tích theo thời gian

Recall giảm dần về cuối sequence: v1 là 88,00% → 83,16% → 76,86%, còn v2 là 83,76% → 79,21% → 74,63%. Vì lát gần gap vẫn có recall 84,77% ở v2, không nên quy toàn bộ suy giảm cho lỗi quy trình/gap; cần ưu tiên kiểm tra nhóm class 5 và các track ít điểm LiDAR.

## Giới hạn suy luận

Các lát mô tả nơi recall giảm và giúp ưu tiên điều tra, nhưng chưa tự chứng minh nguyên nhân gốc. Việc quy phần suy giảm cho MDL/LBL/SNS/PRC phải đối chiếu thêm episode, số điểm LiDAR, khoảng cách, class, gap và bằng chứng trong `triage.json`.
