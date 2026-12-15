# Tái lập số liệu — Nhóm 03098

## Lệnh và giao thức

```text
python -m evalkit --metrics all --v1 --json
python -m evalkit --metrics all --json
```

- Dùng năm sequence `sequence_01`–`sequence_05`.
- BEV IoU tối thiểu: `0.3`.
- Ghép tham lam theo IoU cao nhất trước, không xét class khi ghép.
- Gộp nhóm bằng cách cộng tử số và mẫu số trước khi chia.
- Recall = TP / số hộp nhãn; precision = TP / số hộp dự đoán.
- IDSW là số lần pred ID thay đổi giữa hai lần khớp của cùng track nhãn; Frag là tổng số đoạn khớp liên tiếp trừ một trên mỗi track.

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Ghi chú |
|---|---:|---:|---:|---:|---:|---|
| Recall | v1 | 83,4% | 83,377% | -0,023 điểm % | 5683 / 6816 | Khớp số công bố do làm tròn |
| Recall | v2 | 79,8% | 79,783% | -0,017 điểm % | 5438 / 6816 | Khớp số công bố do làm tròn |
| Precision | v1 | 96,8% | 96,831% | +0,031 điểm % | 5683 / 5869 | Khớp số công bố do làm tròn |
| Precision | v2 | 95,9% | 95,858% | -0,042 điểm % | 5438 / 5673 | Khớp số công bố do làm tròn |
| IDSW | v1 | 49 | 49 | 0 | 49 lần | Theo giao thức mặc định |
| IDSW | v2 | 94 | 94 | 0 | 94 lần | Theo giao thức mặc định |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn - 1 | Theo giao thức mặc định |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn - 1 | Theo giao thức mặc định |

V2 giảm so với v1 **3,595 điểm phần trăm recall** (83,377% xuống 79,783%), tăng IDSW từ 49 lên 94 và tăng Frag từ 207 lên 225. Precision giảm 0,973 điểm phần trăm.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
|---|---:|---:|---:|---:|---:|---:|---:|
| sequence_01 | 1662 | 1450 | 1431 | 86,10% | 98,69% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,47% | 100,00% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,24% | 86,38% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,06% | 98,67% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,85% | 98,85% | 9 | 41 |
| **Gộp** | **6816** | **5869** | **5683** | **83,38%** | **96,83%** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
|---|---:|---:|---:|---:|---:|---:|---:|
| sequence_01 | 1662 | 1378 | 1350 | 81,23% | 97,97% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,28% | 98,94% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,43% | 85,14% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,32% | 97,45% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,18% | 98,05% | 16 | 43 |
| **Gộp** | **6816** | **5673** | **5438** | **79,78%** | **95,86%** | **94** | **225** |

## Kiểm tra độ nhạy

Đổi duy nhất ngưỡng IoU từ 0,3 lên 0,5:

| IoU | Bản | Recall | Precision | IDSW | Frag |
|---:|---:|---:|---:|---:|---:|
| 0,5 | v1 | 82,13% (5598/6816) | 95,38% (5598/5869) | 48 | 221 |
| 0,5 | v2 | 78,62% (5359/6816) | 94,47% (5359/5673) | 92 | 233 |

Kết luận chính không đổi ở IoU 0,5: v2 vẫn thấp hơn v1 về recall và precision, đồng thời có nhiều IDSW/Frag hơn. Chạy thêm `--consecutive-idsw` chỉ để chẩn đoán cho kết quả IDSW v1=27, v2=51; số chính thức ở trên dùng giao thức mặc định của bài.
