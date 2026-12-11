# Pre-label có tiết kiệm công không · Nhóm XeBayTestna

Frame Day 24 đã đo: `s01f58` · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost <A.csv> <B.csv> --frame s01f58`

Xử lý 10 box đầu theo `pp_id` (`p1`–`p10`): giữ nguyên 6 box (`p1`–`p5`, `p7`), sửa 3 box (`p6` hạ đáy `−0,25 m`, `p8` chỉnh cạnh/yaw, `p9` nâng đáy `+0,60 m` từ `−0,57 m`), xóa 1 box ma (`p10`, chìm `−0,87 m` dưới mặt đường); giữ nguyên 30 box sau (`p11`–`p40`), ghi nhận 2 vật thể thật bị model bỏ sót.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 36 | 3 | 1 | 0 | 1.8 |
| pre-label → Day 24 v1 | 17 | 18 | 5 | 2 | 12.5 |
| bản bạn sửa → Day 24 v1 | 20 | 15 | 4 | 2 | 10.7 |

Vẽ mới toàn bộ tốn 1 × số box. Sửa pre-label tiết kiệm được: so với nhãn Day 24 v1 (37 box trong bán kính 50 m), vẽ mới tốn **37,0** đơn vị công còn sửa pre-label chỉ tốn **12,5** đơn vị công → tiết kiệm **24,5 đơn vị công (66,2%)**. Trên 40 box pre-label ban đầu: 17 box dùng được ngay (42,5%), 18 box phải sửa (chủ yếu sai độ cao `E2` ở cự ly > 18 m và Cyclist/Pedestrian), 5 box thừa phải xóa và 2 vật thể thật bị bỏ sót.

Một lỗi `checks.py` bắt được: bắt đúng `E2` + `E3` trên `s01f58:p36` (`Car`, `pp_score = 0,276`, đáy bay cao `+0,49 m`, cạnh lệch `1,03 m`) và `E2` trên box ma `p18` (`Car` ngay tại tâm ego `0,4 m`, `b−gz = +0,44 m`) · Một lỗi nó bỏ sót: bỏ sót box ma `s01f58:p34` (`Car`, `pp_score = 0,287`, `14,8 m`, có `60` điểm LiDAR và `b−gz = +0,23 m` nên qua hết quy tắc `E2/E3/E6`) và không phát hiện được `2` vật thể thật bị thiếu box (`E5`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f58 | p1 | Car | 0,965 | Cự ly gần `9,3 m`, `1.270` điểm LiDAR ôm khít thân xe, đáy sát mặt đường (`b−gz = +0,08 m`), khớp hoàn toàn với Day 24 v1 (`err_ctr = 0,00 m`, `err_yaw = 0,0°`). |
| s01f58 | p2 | Car | 0,957 | Cự ly gần `9,8 m`, `843` điểm LiDAR rõ nét, đáy sát mặt đất (`+0,08 m`), 0 cờ kiểm tra và giữ nguyên khi đối chiếu Day 24 v1. |
| s01f58 | p3 | Car | 0,941 | Cự ly trung bình `16,2 m`, `405` điểm LiDAR, đáy sát đất (`+0,05 m`), kích thước và hướng khớp chuẩn với Day 24 v1. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f58 | p18 | Car | 0,473 | Box ma nằm ngay vị trí xe thu dữ liệu (`dist = 0,4 m`, đáy bay `+0,44 m`), bắt buộc xóa. |
| s01f58 | p34 | Car | 0,287 | Điểm tin cậy rất thấp (`0,287`), không khớp xe thật trong Day 24 v1 (`deleted`), nhưng vẫn qua mặt `checks.py` vì chứa `60` điểm nhiễu. |
| s01f58 | p36 | Car | 0,276 | Điểm tin cậy thấp (`0,276`, cự ly `22,9 m`), đồng thời bị cả cờ `E2` (`b−gz = +0,49 m`) và `E3` (lệch cạnh `1,03 m`, lệch tâm `0,57 m`). |

Tôi tin model ở **class `Car` ở cự ly `< 20 m` có `pp_score ≥ 0,85`** (như `p1`, `p2`, `p3`, `p4` với `400–1.270` điểm LiDAR, 0 cờ lỗi và khớp 100% Day 24 v1), và không tin các box có `pp_score < 0,45` hoặc `Cyclist`/`Pedestrian` ở xa `> 20 m` (nơi tập trung hầu hết 18 box phải sửa và 5 box phải xóa).
