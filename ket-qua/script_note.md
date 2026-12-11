# Ghi chú script · Nhóm XeBayTestna

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

`src/batch_checks.py` triển khai 4 quy tắc cấp lô (`batch_rule_*`) trên các box trong bán kính ngang `≤ 50 m`, đã được hiệu chỉnh sau khi đối chiếu chéo 6 lô (ghi nhận ở Mục 5 của `audit_plan.md`):

- **`batch_rule_base` (`L-Z` – Sai độ cao):** Tính trung vị đáy box (`z − h/2`) so với `REF_BASE` và trung vị `base − ground_z` theo từng class. Chỉ phát cờ khi `n ≥ 15` và **cả hai chỉ số cùng vượt ngưỡng** (`0,25 m` với `Car`; `0,45 m` với `Cyclist`/class khác do làn xe đạp trên vỉa hè cao hơn mặt đường).
  - Bắt được: **`lo6: L-Z`** (`Car` đáy `−1,230 m` vs `−1,74 m`, `b−gz = +0,518 m`; `Cyclist` đáy `−0,890 m` vs `−1,56 m`, `b−gz = +0,555 m`; `Pedestrian` `b−gz = +0,873 m`).
- **`batch_rule_size` (`L-SIZE` – Sai kích thước):** Tính trung vị `(l, w, h)`, tỉ lệ nằm trong Bảng 4.3 và tỉ lệ cờ `E3`. Chỉ phát cờ khi `n ≥ 15` và (`valid_rate < 0,30` hoặc `e3_rate > 0,20` kèm `valid_rate < 0,40`).
  - Bắt được: **`lo4: L-SIZE`** (`Car`, `n=135`, trung vị `3,540 × 1,486 × 1,274 m`, `0,0%` trong Bảng 4.3, `e3_rate = 35,6%`).
- **`batch_rule_xy` (`L-XY` – Lệch vị trí mặt bằng):** Tính vector lệch trung vị `(dx, dy)` giữa tâm đám điểm `ctx.points_in` (box có `≥ 10` điểm) và tâm box trên các class có `n ≥ 10`. Chỉ phát cờ cấp lô khi `Cyclist` (vật thể nhỏ, ít bị thiên lệch tự che khuất một mặt như `Car`) cũng vượt `0,20 m`.
  - Bắt được: **`lo1: L-XY`** (`Car` `dx = −0,198, dy = +0,053, offset = 0,205 m`; `Cyclist` `dx = −0,174, dy = +0,225, offset = 0,284 m`).
- **`batch_rule_yaw` (`L-YAW` – Ngược hướng `Cyclist`):** So góc yaw của `Cyclist` với `Car` gần nhất trong bán kính `8 m` (`ctx.neighbors`). Phát cờ ứng viên khi có `≥ 5` cặp và tỉ lệ lệch `> 135°` vượt `40%` (bắt buộc xác nhận ảnh camera).
  - Bắt được: **`lo3: L-YAW`** (`7/17 = 41,2%` cặp ngược hướng, trung vị chênh góc `107,89°`).

**Tổng hợp kết quả:**
- Trước sửa (`ket-qua/batch_report.json`): `516` cờ box; **4 lô có cờ**: `lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`; **2 lô sạch**: `lo2:L-NONE`, `lo5:L-NONE`.
- Sau sửa (`ket-qua/batch_report_sau_sua.json`): giảm xuống `394` cờ box; **0/6 lô còn cờ** (`L-NONE` toàn bộ).

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

Ở phiên bản ngưỡng ban đầu (theo kế hoạch trước khi thấy phân bố thực tế của 6 lô), script phát sinh 4 nhóm cảnh báo nhầm rõ rệt:

- **`L-SIZE` ở cả 5 lô không lỗi (`lo1`, `lo2`, `lo3`, `lo5`, `lo6`):** Ngưỡng `valid_rate < 0,75` làm cả 5 lô sạch đều bị cờ trên `Car`, vì PointPillars tự nhiên sinh hộp `Car` hơi gọn (`l ≈ 4,0 m`, chỉ `51%–69%` nằm trọn trong Bảng 4.3 dù `e3_rate` chỉ `0%–1,6%`). Ngoài ra ở `lo2`, `Cyclist` có 6 box xe đạp đỗ không có người (`h = 0,92–1,17 m`, `e3_rate = 26,7%`), và ở `lo5`, `Pedestrian` chỉ có `n=10` box (`valid_rate = 20%`).
- **`L-XY` ở `lo2` (`Car` `0,465 m`) và `lo6` (`Car` `0,315 m`):** LiDAR chỉ phản xạ bề mặt phía gần xe thu dữ liệu (self-occlusion) trên thân `Car` dài `4,4 m`, kéo tâm cụm điểm về phía gần ego dù box đã đặt đúng vật thể (kiểm chứng bằng `Cyclist` ở `lo2` lệch `0,079 m`, ở `lo6` chỉ `0,013 m`).
- **`L-Z` ở `lo3` (`Pedestrian` `n=7`), `lo5` (`Pedestrian` `n=10`), và `lo1`/`lo4` (`Cyclist`):** `Pedestrian` ở `lo3` lệch `REF_BASE` `0,270 m` nhưng sát mặt đất (`b−gz = +0,005 m`); `Pedestrian` ở `lo5` lại dao động 2 chiều mạnh (`−0,455` đến `+1,065 m`); `Cyclist` ở `lo1`/`lo4` chạy trên làn đường xe đạp cao hơn mặt đường chính (`Car` sát đất `+0,068` đến `+0,091 m`).

Nhóm đã hiệu chỉnh ngưỡng và ghi dòng `thay đổi 13:45` trong `ket-qua/audit_plan.md` để loại bỏ các cảnh báo nhầm này.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

Script thuần hình học không thể tự xác nhận các lỗi sau:
- **Ngược hướng 180° trên `Car` hoặc trên lô thưa cặp (`lo2` chỉ có `0/3` cặp `Cyclist–Car ≤ 8 m`):** Không phân biệt được đầu xe hay đuôi xe chỉ từ kích thước box.
- **Sai class (`E4`), thiếu box thật (`E5`) và phân biệt box ma (`E6`) với xe ở xa/bị che khuất (`30–50 m`).**
- **Xe đạp đỗ không có người ở `lo2` (`h ≈ 1,1 m`)** so với lỗi co giãn hàng loạt `L-SIZE`.

**Cách nhóm bù:**
1. Với lô bị script cảnh báo (`lo1`, `lo3`, `lo4`, `lo6`): mở tối đa 3 box đại diện (`10–30 m`, có xem Top view, Side view và ảnh camera) để xác nhận kiểu lỗi và chiều lệch trước khi sửa bằng `scripts/fix_lot.py`.
2. Với lô sạch (`lo2`, `lo5`): vẫn mở kiểm chứng 3 box (có soi ảnh camera) để loại trừ lỗi hướng `L-YAW` và giải thích cờ `E2`/`E3` rải rác.
3. Sau khi sửa, mở thêm tối thiểu 2 box khác ở Vòng 3 để xác minh chất lượng sau sửa trước khi chốt `Release`.
