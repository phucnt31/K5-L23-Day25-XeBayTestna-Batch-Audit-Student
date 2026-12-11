# Báo cáo lỗi model · Nhóm XeBayTestna

## 1. Tóm tắt

Trong 6 lô pre-label 3D (`lo1`–`lo6`, tổng `1.052` box trong bán kính `50 m`), nhóm phát hiện và xác nhận **4 lô mắc lỗi hàng loạt (`L-*`)** và **2 lô sạch (`lo2`, `lo5`)**:
- **`lo1` (`L-XY` toàn lô):** toàn bộ 3 class bị dịch ngang khoảng `(+0,35; −0,35) m` so với cụm điểm LiDAR (`Car` lệch `0,205 m`, `Cyclist` `0,284 m`, `18` cờ `E6`); đã sửa `dx = −0,35, dy = +0,35` trên `220` box → `Cyclist` lệch về `0,024 m`, `E6` giảm `18 → 5`.
- **`lo3` (`L-YAW` trên `Cyclist`):** `7/17` cặp `Cyclist–Car ≤ 8 m` ngược hướng (`41,2%`), soi `cam08`/`cam06` xác nhận `3/3` box `Cyclist` ngược `180°`; đã sửa `dyaw = +3,1416 rad` trên `38` box `Cyclist` → tỉ lệ ngược hướng giảm `41,2% → 17,6%`.
- **`lo4` (`L-SIZE` trên `Car`):** `135` box `Car` bị thu nhỏ `~0,86×` giữ đáy cố định (`3,54 × 1,49 × 1,27 m`, `0%` trong Bảng 4.3, `48` cờ `E3`); đã sửa `--scale-l/w/h 1.16 --keep-base` → `4,11 × 1,72 × 1,48 m`, `53%` trong Bảng 4.3, `E3` giảm `48 → 1`.
- **`lo6` (`L-Z` toàn lô):** cả 3 class bay cao hơn mặt đất (`Car +0,518 m`, `Cyclist +0,555 m`, `Pedestrian +0,873 m`, `135` cờ `E2`); đã sửa `dz = −0,45 m` trên `192` box → `Car b−gz = +0,068 m`, `Cyclist +0,105 m`, `E2` giảm `135 → 73`.
- Sau khi sửa, `batch_report_sau_sua.json` ghi nhận **0/6 lô còn cờ lỗi cả lô** (`394` cờ lẻ phân bố đều).

## 2. Lỗi theo class × khoảng cách × batch

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 (34%); mở 2, sai 1 | 22/55 (40%); mở 1, sai 1 | 24/57 (42%) | flags.csv + audit_log.csv |
| lo1 | Cyclist | 7/9 (78%); mở 1, sai 1 | 23/35 (66%); mở 1, sai 0 | 8/25 (32%) | flags.csv + audit_log.csv |
| lo1 | Pedestrian | 0/1 (0%) | 2/3 (67%) | 4/5 (80%) | flags.csv + audit_log.csv |
| lo2 | Car | 1/17 (6%); mở 1, sai 1 | 3/17 (18%) | 4/27 (15%) | flags.csv + audit_log.csv |
| lo2 | Truck | 0/3 (0%) | 1/3 (33%) | 0/2 (0%) | flags.csv + audit_log.csv |
| lo2 | Bus | – | – | 1/2 (50%) | flags.csv + audit_log.csv |
| lo2 | Cyclist | 0/3 (0%); mở 1, sai 0 | 5/16 (31%); mở 1, sai 1 | 4/11 (36%) | flags.csv + audit_log.csv |
| lo2 | Pedestrian | 1/3 (33%) | 0/5 (0%) | 1/5 (20%) | flags.csv + audit_log.csv |
| lo3 | Car | 4/31 (13%) | 6/43 (14%) | 23/64 (36%) | flags.csv + audit_log.csv |
| lo3 | Cyclist | 4/9 (44%); mở 3, sai 2 | 5/15 (33%); mở 2, sai 1 | 6/14 (43%) | flags.csv + audit_log.csv |
| lo3 | Pedestrian | – | 1/3 (33%) | 2/4 (50%) | flags.csv + audit_log.csv |
| lo4 | Car | 17/28 (61%); mở 5, sai 3 | 24/51 (47%) | 24/56 (43%) | flags.csv + audit_log.csv |
| lo4 | Cyclist | 3/4 (75%) | 10/16 (62%) | 1/10 (10%) | flags.csv + audit_log.csv |
| lo4 | Pedestrian | – | 0/2 (0%) | 2/3 (67%) | flags.csv + audit_log.csv |
| lo5 | Car | 8/29 (28%); mở 1, sai 0 | 17/36 (47%) | 16/58 (28%) | flags.csv + audit_log.csv |
| lo5 | Cyclist | 3/4 (75%); mở 1, sai 0 | 9/24 (38%) | 6/21 (29%) | flags.csv + audit_log.csv |
| lo5 | Pedestrian | 2/2 (100%); mở 1, sai 1 | 3/6 (50%) | 2/2 (100%) | flags.csv + audit_log.csv |
| lo6 | Car | 29/32 (91%); mở 1, sai 0 | 32/51 (63%); mở 2, sai 2 | 32/45 (71%) | flags.csv + audit_log.csv |
| lo6 | Cyclist | 9/9 (100%); mở 1, sai 1 | 25/31 (81%); mở 1, sai 0 | 6/19 (32%) | flags.csv + audit_log.csv |
| lo6 | Pedestrian | – | 2/3 (67%) | 2/2 (100%) | flags.csv + audit_log.csv |

Ô = box có cờ script / tổng box của nhóm đó (bán kính `50 m`); `mở a, sai b` = số box đã mở trong `audit_log.csv` và số box xác nhận có mã `E`.

| Batch | Mã | Số box xác nhận khi mở |
|---|---|---:|
| lo1 | E7 | 3 |
| lo2 | E1 | 1 |
| lo2 | E3 | 1 |
| lo3 | E1 | 3 |
| lo4 | E3 | 3 |
| lo5 | E3 | 1 |
| lo6 | E2 | 3 |

**Đọc bảng:**
- Lỗi đặc thù từng lô nổi bật rõ khi so chéo 6 lô: `lo6` có tỉ lệ cờ `Car < 15 m` lên tới `91%` và `Cyclist < 15 m` `100%` (do `L-Z`), `lo4` có `Car < 15 m` `61%` (`48` cờ `E3` do `L-SIZE`), `lo1` có `Car`/`Cyclist` đều bị `E7`/`E6` trên mọi dải cự ly (do `L-XY`), còn `lo3` có `3/3` box `Cyclist` mở ở Vòng 2 ngược hướng (`L-YAW`).
- Ngược lại, tỉ lệ cờ tăng ở dải **`30–50 m`** (đặc biệt `E2`/`E6` trên `Car` `lo3` tăng từ `13%` lên `36%`, `Pedestrian` `50%–100%`) lặp tương đồng ở mọi lô — đây là **đặc trưng tự nhiên của model PointPillars ở cự ly xa/điểm thưa**, không làm lô hỏng (vẫn **Release** sau khi xử lý lỗi cả lô).

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | quy trình | Lỗi dịch ngang đồng nhất `(dx ≈ +0,35; dy ≈ −0,35) m` trên cả 3 class (`batch_report.json`: `Car 0,205 m`, `Cyclist 0,284 m`; `audit_log.csv` dòng 5–7; `18` cờ `E6`) — dấu hiệu sai tham số chuyển hệ tọa độ / ngoại tham chiếu khi xuất pre-label cho lô. |
| lo3 | model | Chỉ duy nhất class `Cyclist` bị ngược hướng `180°` trong khi `Car` đúng hướng (`batch_report.json`: `7/17 = 41,2%`; `audit_log.csv` dòng 13–15 trên `cam08`/`cam06`) — dấu hiệu sai quy ước góc `yaw` theo class ở bước hậu xử lý đầu ra model. |
| lo4 | quy trình | Chỉ class `Car` bị co kích thước đồng đều `~0,86×` giữ nguyên đáy box (`batch_report.json`: `3,54 × 1,49 × 1,27 m`, `0%` trong Bảng 4.3, `48` cờ `E3`; `audit_log.csv` dòng 2–4) — dấu hiệu áp nhầm hệ số scale kích thước riêng cho class `Car` trong pipeline tạo lô. |
| lo6 | cảm biến | Toàn bộ 3 class (`Car`, `Cyclist`, `Pedestrian`) cùng nâng độ cao `+0,45` đến `+0,55 m` trên mọi frame (`batch_report.json`: `Car +0,518 m`, `Cyclist +0,555 m`, `135` cờ `E2`; `audit_log.csv` dòng 23–25) — dấu hiệu lệch tham số độ cao mặt đất / hiệu chuẩn trục `z` của cảm biến LiDAR cho lô này. |
| Toàn bộ 6 lô (lỗi lẻ) | model | Các lỗi rải rác xuất hiện ở cả lô sạch `lo2`, `lo5`: ngược hướng lẻ `E1` (`lo2 s01f44:p29`), box xe đạp đỗ thấp `h ≈ 1,15 m` (`lo2 s01f05:p3`), cờ `E2`/`E6` tăng mạnh ở cự ly `30–50 m` và `Pedestrian` trên vỉa hè. |

## 4. So với Day 24

Đối chiếu trực tiếp từ bài lab Day 24 (`r2_L1_T.csv`, đối chiếu trên `s01f58` ở `prelabel_report.md`) với 6 lô pre-label hôm nay:

- **Điểm yếu 1 của nhóm ở Day 24 — Sai độ cao đáy box (`E2`) và bám mặt đất trên vật thể ở xa / vỉa hè (`> 20 m`, `Cyclist`, `Pedestrian`):**
  - Ở Day 24, người gán thủ công dễ đặt đáy box nổi hoặc chìm khi không xoay kỹ Side view ở cự ly xa.
  - Ở pre-label PointPillars hôm nay, lỗi này **giống nhau về vị trí phát sinh nhưng trầm trọng hơn khi hỏng cả lô**: ngay trên frame T1 `s01f58`, `15/18` box phải sửa và `4/5` box thừa bị cờ `E2` ở cự ly `> 18 m`; trên `lo6`, lỗi `L-Z` đẩy toàn bộ `135/192` box bị cờ `E2` (cả ở `< 15 m`).
- **Điểm yếu 2 của nhóm ở Day 24 — Nhầm hướng `yaw` (`E1`) ở vật thể nhỏ (`Cyclist`) và sót/dư box ở cự ly xa (`E5`/`E6`):**
  - Ở Day 24, người gán dễ bỏ qua việc kiểm tra camera phụ nên đánh ngược đầu `Cyclist` hoặc bỏ sót vật bị che khuất (`E5`).
  - Ở pre-label hôm nay: model **lặp đúng điểm yếu về `yaw` và box thừa ở `score` thấp** — trên T1 `s01f58` model sinh `5` box thừa (như `p18` ngay trên xe ego, `p34` `score = 0,287`) và bỏ sót `2` vật thể thật; trên `lo3`, toàn bộ `38` box `Cyclist` bị ngược `180°` và trên lô sạch `lo2` vẫn có lỗi lẻ `E1` trên `Car` (`s01f44:p29`).
- **Khác biệt lớn nhất giữa người gán (Day 24) và model (Day 25):** Lỗi người gán ở Day 24 thường rải rác theo từng frame/người gán (không đồng đều), còn lỗi pipeline/model ở Day 25 thường **lặp đồng loạt trên cả một class hoặc cả lô** (`L-XY`, `L-YAW`, `L-SIZE`, `L-Z`) nhưng lại sửa nhanh bằng một phép biến đổi duy nhất trong `fix_lot.py`.

## 5. Chưa xem

Theo bảng Mục 2 và `audit_log.csv` (`26/40` lượt đã mở), nhóm còn các vùng sau **chưa mở box soi ở T4** (ghi trung thực để làm đầu vào cho Slide 4):
- **Dải khoảng cách `30–50 m`** trên cả 6 lô: chưa mở box nào ở dải `30–50 m` trong T4 vì ưu tiên ngân sách cho dải `8–28 m` có mật độ điểm LiDAR và ảnh camera rõ nét hơn (đã bù bằng rút mẫu QC 60 box phủ toàn bộ `0–50 m` ở T6).
- **Class `Truck` (`n=8`) và `Bus` (`n=2`) của `lo2`:** chưa mở trong T4 vì số lượng quá nhỏ (`n < 10`), `Truck` đạt `100%` Bảng 4.3 và không vượt ngưỡng cấp lô.
- **Class `Pedestrian` ở `lo1`, `lo2`, `lo3`, `lo4`, `lo6`:** mới mở kiểm chứng `Pedestrian` ở `lo5` (`s01f18:p21`); các lô còn lại chỉ có `5–13` box nên chưa tiêu tốn lượt mở T4.
- **Class `Car` ở `lo3` và `Cyclist` ở `lo4`:** trong T4 tập trung vào class có cảnh báo (`Cyclist` ở `lo3`, `Car` ở `lo4`); `Car` `lo3` và `Cyclist` `lo4` được kiểm chứng qua mẫu QC ở T6.
