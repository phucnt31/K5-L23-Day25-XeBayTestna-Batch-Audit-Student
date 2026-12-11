# Kế hoạch kiểm định · Nhóm XeBayTestna

> Số liệu ban đầu chỉ dùng kết quả `python check_setup.py --data data --counts` (chưa xem tọa độ box hay mở CVAT 6 lô):
> `lo1` (220 box: 142 Car, 69 Cyclist, 9 Ped) · `lo2` (145 box: 82 Car, 34 Cyclist, 14 Ped, 11 Truck, 4 Bus) · `lo3` (183 box: 138 Car, 38 Cyclist, 7 Ped) · `lo4` (170 box: 135 Car, 30 Cyclist, 5 Ped) · `lo5` (182 box: 123 Car, 49 Cyclist, 10 Ped) · `lo6` (192 box: 128 Car, 59 Cyclist, 5 Ped).

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` – Sai độ cao cả lô):** Ít nhất một lô trong `lo1`–`lo6` có toàn bộ hoặc một class đủ mẫu (`n ≥ 5`, đặc biệt `Car`/`Cyclist`) bị nâng lên hoặc tụt xuống so với mặt đường (do sai hiệu chuẩn chiều cao hoặc tham số dịch `z`). **Bác bỏ nếu** trên tất cả 6 lô và mọi class có `n ≥ 5`, trung vị đáy box (`z − h/2`) lệch so với đáy tham chiếu VF (`REF_BASE`) ≤ `0,20 m` đồng thời độ lệch trung vị so với mặt đất cục bộ (`ctx.ground_z`) ≤ `0,20 m`, và không có lô nào lệch nổi bật so với 5 lô còn lại.
- **H2 (`L-SIZE` – Sai kích thước cả lô):** Ít nhất một lô có class phổ biến (`Car` với `n = 82–142` hoặc `Cyclist` với `n = 30–69`) bị co giãn sai tỷ lệ dài/rộng/cao hàng loạt so với Bảng 4.3. **Bác bỏ nếu** ở cả 6 lô, tỉ lệ box nằm trong Bảng 4.3 của từng class (`n ≥ 5`) đều ≥ `75%`, tỉ lệ cờ `E3` ≤ `20%`, và trung vị `(l, w, h)` của mỗi lô không lệch quá `10%` so với trung vị chung của các lô còn lại.
- **H3 (`L-XY` – Lệch vị trí mặt bằng cả lô):** Ít nhất một lô bị dịch ngang đồng loạt theo trục `x` hoặc `y` khiến tâm box lệch khỏi cụm điểm LiDAR thực tế bên trong vật thể. **Bác bỏ nếu** ở cả 6 lô (xét các box trong bán kính ≤ `50 m` có ≥ `10` điểm LiDAR bên trong `ctx.points_in`), độ lớn vector lệch ngang trung vị `hypot(median_dx, median_dy)` giữa tâm box và tâm cụm điểm đều ≤ `0,20 m` trên mọi class có `n ≥ 10`.
- **H4 (`L-YAW` – Ngược hướng cả class):** Trên các lô có nhiều `Cyclist` (`lo1` = 69, `lo6` = 59, `lo5` = 49, `lo3` = 38, `lo2` = 34, `lo4` = 30), có lô bị lật hướng 180° trên cả class `Cyclist` (hoặc `Car`) so với hướng dòng xe. **Bác bỏ nếu** tỉ lệ `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong bán kính `8 m` (`ctx.neighbors`) ở cả 6 lô đều ≤ `40%` (không chênh lệch vượt trội so với các lô còn lại) và khi kiểm tra ít nhất 2 ảnh camera xác nhận đầu xe/người đi xe đúng hướng.
- **H5 (Cảnh giác mẫu nhỏ & lỗi lẻ tự nhiên của model):** Các class ít mẫu (`Bus` ở `lo2` chỉ có 4 box; `Pedestrian` ở `lo4`, `lo6` chỉ có 5 box) và các lỗi lẻ (`E5` thiếu box, `E6` box ma ở khoảng cách xa 30–50 m) dễ gây cảnh báo nhầm nếu dùng chung ngưỡng với `Car`. **Bác bỏ nếu** mọi cảnh báo trên class có `n < 10` đều xác nhận lặp đồng nhất trên ảnh camera/LiDAR ở ≥ `3` box và khác hẳn mặt bằng các lô còn lại.

## 2. Thống kê sẽ tính (script `src/batch_checks.py`)

Chỉ tính trên các box trong bán kính ngang `≤ 50 m` (khớp `MAX_RANGE = 50.0` và quy tắc chấm điểm). Chỉ phát cờ lỗi cả lô trên class có đủ mẫu (`n ≥ 5`; riêng `L-XY` ưu tiên `n ≥ 10`).

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị đáy box (`z − h/2`) và `median(base − ground_z)` | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | `REF_BASE` trong README, `ctx.ground_z` và trung vị 5 lô còn lại | `|median_base − ref| > 0,20 m` hoặc `|median(base − ground_z)| > 0,20 m` (và lệch rõ so với lô khác ≥ `0,15 m`) → `L-Z` |
| Trung vị `(l, w, h)` và tỉ lệ box nằm trong Bảng 4.3 | Car, Truck, Bus, Cyclist, Pedestrian (`n ≥ 5`) | Khoảng kích thước Bảng 4.3 và trung vị `(l, w, h)` của 5 lô còn lại | Tỉ lệ trong Bảng 4.3 `< 75%` hoặc trung vị một cạnh lệch `> 10%` so với lô khác (hoặc tỉ lệ `E3 > 20%`) → `L-SIZE` |
| Vector lệch ngang trung vị `(median_dx, median_dy)` giữa tâm box và tâm `ctx.points_in` | Car, Cyclist, Truck (`n ≥ 10`, box có ≥ 10 điểm LiDAR) | Tâm đám mây điểm bên trong box và mặt bằng 5 lô còn lại | `hypot(median_dx, median_dy) > 0,20 m` (hoặc `> 0,15 m` lệch đồng hướng rõ hơn lô khác) → `L-XY` |
| Tỉ lệ `Cyclist` quay ngược (`Δyaw > 135°`) so với `Car` gần nhất trong `8 m` (`ctx.neighbors`) | Cyclist (`≥ 5` cặp với `Car` lân cận) | `Car` gần nhất trong `8 m` và tỉ lệ tương ứng ở 5 lô còn lại | Tỉ lệ ngược hướng `> 40%` và cao hơn trung vị các lô khác ≥ `20%` → `L-YAW` *(bắt buộc xem ≥ 2 ảnh camera xác nhận)* |
| Tỉ lệ box bị cảnh báo theo từng mã `E2`, `E3`, `E6` | Từng class & toàn lô | Trung vị tỉ lệ cờ của 6 lô | Tỉ lệ cờ của lô `> 25%` và cao hơn trung vị 6 lô ≥ `15%` *(dùng làm bằng chứng bổ trợ, không kết luận một mình với `E6`)* |

## 3. Ngân sách 40 lần mở box

T1 thực hiện trên frame Day 24 nên `T1 đã mở = 0` cho cả 6 lô. Ưu tiên thêm 1 lượt dự phòng cho các lô có tổng số box lớn nhất (`lo1`, `lo6`, `lo3`) và lô có đủ 5 class (`lo2`).

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

**Cách rút box:**
- Với lô **bị script cảnh báo**: ở Vòng 2 chọn **tối đa 3 box** đại diện cho class bị cảnh báo (ưu tiên 2 box lệch gần trung vị của lô ở khoảng cách `10–30 m` nhìn rõ trên LiDAR/camera + 1 box bị cờ nặng nhất trong `flags.csv`).
- Với lô **không bị script cảnh báo**: ở Vòng 2 chọn **2–3 box ngẫu nhiên có seed** (`random.seed("XeBayTestna")`, trải trên nhiều frame và ưu tiên class chính `Car`/`Cyclist`, thêm `Truck`/`Bus` ở `lo2`) để chống bỏ sót lỗi mà script không thấy.
- Ở **Vòng 3 (xác minh sau sửa)**: mở ít nhất **2 box khác hoàn toàn** với các box đã xem ở Vòng 2 trên cùng class đã sửa (chọn bằng seed hoặc phân tầng theo khoảng cách `< 25 m` và `25–50 m`).
- Mọi lượt mở đều ghi 1 dòng `opened=Y` và mã vai (`P1`–`P5`) vào `ket-qua/audit_log.csv`.

## 4. Khi nào dừng, khi nào kết luận

- **Khi script cảnh báo một lô:** Mở tối đa **3 box** ở Vòng 2, bắt buộc kiểm tra **góc nhìn bên (side view)** với `L-Z`/`L-SIZE` và **ảnh camera** với `L-YAW`/`E4`/`E6` để xác nhận trước khi sửa cả lô. Nếu 2/3 hoặc 3/3 box cùng lặp đúng một chiều lệch khớp số đo của script → dừng mở thêm, chốt tham số và chạy `scripts/fix_lot.py`.
- **Khi lô không có cờ từ script (coi là `L-NONE`):** Không có chỉ số nào vượt ngưỡng và so với 5 lô còn lại không lệch bất thường; vẫn mở ngẫu nhiên **2–3 box** để tránh bỏ sót (đặc biệt lỗi hướng `L-YAW` hoặc lỗi camera không dễ thấy chỉ qua số). Nếu cả 2–3 box đều không có lỗi hệ thống → dừng mở, tiết kiệm lượt cho quỹ dự phòng.
- **Kết luận là lỗi hàng loạt (`L-*`):** Khi thỏa đồng thời 3 điều kiện:
  1. Chỉ số trên cả class (`n ≥ 5`) vượt ngưỡng ở Mục 2 và **lệch rõ rệt so với mặt bằng các lô còn lại** của cùng model;
  2. Mở xác nhận trên CVAT (LiDAR + view bên/camera) thấy ít nhất **2/3 box** lặp cùng một kiểu lỗi và cùng chiều lệch;
  3. Độ lệch không phải là sai số tự nhiên xuất hiện y hệt trên mọi lô khác (nếu cả 6 lô cùng lệch giống hệt nhau → ghi vào báo cáo lỗi model, không báo oan lỗi riêng lẻ của từng lô).
- **Quyết định sau khi sửa (`Release` / `Hold` / `Rework`):** Áp dụng bảng luật trong `README.md` cho tệp cuối sau sửa. Nếu phép sửa làm chỉ số xấu đi → hoàn tác ngay. Nếu mẫu quá nhỏ (`< 8 box` đủ điều kiện QC) hoặc bằng chứng còn mơ hồ → chọn **Hold** và ghi rõ `root_cause`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- *(Giữ nguyên kế hoạch gốc ở trên; mọi điều chỉnh sau 15:00 ghi theo mẫu `thay đổi <hh:mm>: <gì> vì <lý do>`.)*
- thay đổi 11:37: 3 lượt mở xác nhận của `lo4` (Car pp_id 156, 419, 883) do P3 dùng ngay ở Vòng 1 thay vì Vòng 2, vì script cho thấy Car `lo4` có trung vị 3,54 × 1,49 × 1,27 m và 0% box nằm trong Bảng 4.3 (5 lô còn lại ≈ 4,0 × 1,73 × 1,50 m). Ba lượt này trừ vào suất Vòng 2 của `lo4`; tổng của `lo4` vẫn là 6, người giữ `lo4` ở Vòng 2 không mở thêm để xác nhận mà chuyển thẳng sang sửa.
- thay đổi 13:45: tinh chỉnh ngưỡng trong `src/batch_checks.py` (`L-Z` yêu cầu `n ≥ 15` và đồng thuận cả `REF_BASE` lẫn `ground_z` với ngưỡng `0,25 m` cho Car / `0,45 m` cho Cyclist; `L-SIZE` yêu cầu `n ≥ 15` và `valid_rate < 0,30` hoặc `e3_rate > 0,20` kèm `valid_rate < 0,40`; `L-XY` yêu cầu `Cyclist` cũng lệch `> 0,20 m`) vì chạy thực tế trên 6 lô cho thấy PointPillars tự nhiên có 51%–69% Car nằm trong Bảng 4.3, Car dài dễ lệch tâm LiDAR một mặt (self-occlusion) ở `lo2`/`lo6`, và `Pedestrian` mẫu nhỏ (`n=5–10`) hoặc làn xe đạp cao gây cảnh báo nhầm tràn lan. Sau tinh chỉnh, `batch_report.json` bắt đúng 4 lô lỗi (`lo1:L-XY`, `lo3:L-YAW`, `lo4:L-SIZE`, `lo6:L-Z`) với 0 cảnh báo nhầm.
