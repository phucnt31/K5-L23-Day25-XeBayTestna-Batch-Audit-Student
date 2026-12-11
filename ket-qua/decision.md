# Quyết định cho 6 batch · Nhóm XeBayTestna

Seed QC: `random.seed("XeBayTestna")` · lệnh: `python scripts/qc_sample.py draw data --group XeBayTestna --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (mỗi lô 8–12 box trong bán kính 50 m, đủ ngưỡng tối thiểu 60 box và ≥ 8 box/lô).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | **Release** | `L-XY` (đã sửa) | 2/12 (16,7%) | 0 | quy trình | Trước sửa: `Car 0,205 m`, `Cyclist 0,284 m`, `18` cờ `E6`. Sau sửa `dx=−0,35, dy=+0,35` (`lo1_fixed.json`): `Car 0,109 m`, `Cyclist 0,024 m`, `E6=5`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). QC: 0 lỗi nặng, lặp nhiều nhất `E2 1/12` (≤ 30%). |
| lo2 | **Release** | `L-NONE` | 0/9 (0,0%) | 0 | — | Không có lỗi cả lô: `Car 4,39×1,83×1,56 m`, đáy `−1,75 m` (`b−gz=+0,079 m`), `Truck`/`Pedestrian` 100% trong Bảng 4.3, `cam07` xác nhận `Cyclist` đúng hướng. Chỉ có lỗi lẻ `E1`/`E3` (xe đạp đỗ). QC: `0/9` lỗi chính/nặng. |
| lo3 | **Release** | `L-YAW` Cyclist (đã sửa) | 0/9 (0,0%) | 0 | model | Trước sửa: `7/17 (41,2%)` cặp `Cyclist–Car` ngược hướng, `cam08`/`cam06` xác nhận `3/3` ngược `180°`. Sau sửa `--class Cyclist --dyaw 3.1416` (`lo3_fixed.json`): ngược hướng giảm `41,2% → 17,6%`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). QC: `0/9` lỗi chính/nặng. |
| lo4 | **Release** | `L-SIZE` Car (đã sửa) | 0/10 (0,0%) | 0 | quy trình | Trước sửa: `Car 3,54×1,49×1,27 m`, `0%` Bảng 4.3, `48` cờ `E3`. Sau sửa `--class Car --scale-l/w/h 1.16 --keep-base` (`lo4_fixed.json`): `4,11×1,72×1,48 m`, `53%` Bảng 4.3, `E3=1`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). QC: `0/10` lỗi chính/nặng. |
| lo5 | **Release** | `L-NONE` | 3/12 (25,0%) | 0 | — | Không có lỗi cả lô: `Car 4,12×1,74×1,50 m` (69% Bảng 4.3, `0` cờ `E3`), đáy `−1,62 m`, `Cyclist` `94%` Bảng 4.3, ngược hướng `13%` (thấp nhất 6 lô). QC: `3/12` lỗi `E6` lẻ ở cự ly gần/bị che (25% ≤ 30%), 0 lỗi nặng. |
| lo6 | **Release** | `L-Z` (đã sửa) | 0/8 (0,0%) | 0 | cảm biến | Trước sửa: `Car` đáy `−1,23 m` (`b−gz=+0,518 m`), `Cyclist +0,555 m`, `135` cờ `E2`. Sau sửa `dz=−0,45` (`lo6_fixed.json`): `Car −1,68 m` (`b−gz=+0,068 m`), `Cyclist +0,105 m`, `E2=73`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). QC: `0/8` lỗi chính/nặng. |

Luật quyết định nhóm dùng: giữ nguyên luật trong `README.md` và `scripts/qc_sample.py summary` (áp dụng cho **tệp cuối sau khi sửa**: chọn `Hold` nếu `< 8` box đủ điều kiện QC hoặc bằng chứng mơ hồ; chọn `Rework` nếu sau sửa vẫn còn lỗi cả lô hoặc cùng một mã lỗi chính lặp `> 30%` trong mẫu QC; chọn `Release` cho các lô đã sửa sạch hoặc lô gốc sạch, lỗi lẻ ghi vào phiếu lỗi). Cả 6 lô sau sửa đều sạch cờ trên `batch_report_sau_sua.json` và đạt `Release` trên `qc_sample.py summary`.
