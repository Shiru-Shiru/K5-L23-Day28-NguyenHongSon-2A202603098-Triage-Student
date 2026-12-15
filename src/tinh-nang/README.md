# CVAT Pre-Close QC Guard (`src/tinh-nang/cvat_qc_guard.py`)

Công cụ kiểm định tự động 5 sequence trên `student_pack/` (6.816 hộp nhãn, 1.763 track) trước khi đóng job CVAT, đồng thời kiểm tra tuần tự `ket-qua/fixes.csv`.

## Cách chạy (≤ 5 dòng)

```sh
python3 -m pip install -r requirements.txt
python3 src/tinh-nang/cvat_qc_guard.py --validate-fixes ket-qua/fixes.csv
```
Mở rộng: thêm `--seq sequence_03` để lọc 1 sequence hoặc `--json` để xuất báo cáo máy đọc được.
