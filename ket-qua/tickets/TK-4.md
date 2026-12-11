# TK-4 · Lỗi nâng độ cao đáy box toàn lô (L-Z) tại lo6

- **Mã:** TK-4
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ `192` box trên cả 3 class (`Car`, `Cyclist`, `Pedestrian`) ở `lo6` bị nâng lơ lửng cao hơn mặt đường khoảng `+0,45` đến `+0,55 m` trên cả 6 frame, làm phát sinh `135/192` (`70,3%`) cờ `E2` (cao nhất trong 6 lô).
- **Bằng chứng:** `batch_report.json` (`batch_rule_base`: `Car n=128, median_base=−1,230 m vs ref −1,74 m, b−gz=+0,518 m`; `Cyclist n=59, median_base=−0,890 m vs ref −1,56 m, b−gz=+0,555 m`; `Pedestrian n=5, b−gz=+0,873 m`); `flags.csv` (`135` cờ `E2` ở `lo6` so với `15–90` ở các lô khác); `audit_log.csv` dòng 23–25 (Vòng 2 `P1` xem Side view 3/3 box xác nhận đáy box bay lơ lửng trên mặt đất) và dòng 26–27 (Vòng 3 `P2` xác minh sau hạ `dz = −0,45 m` đáy box chạm sát mặt đường và hết cờ `E2`).
- **Ví dụ:** `s04f47:p1` (`pp_id=875`, Car), `s02f34:p7` (`pp_id=253`, Car), `s01f43:p5` (`pp_id=487`, Cyclist); xác minh sau sửa: `s01f56:p11` (`pp_id=573`, Car), `s03f57:p22` (`pp_id=646`, Cyclist).
- **Tác động:** Ảnh hưởng toàn bộ `192` box (`128` Car, `59` Cyclist, `5` Pedestrian) của `lo6`. Nếu Release bản gốc, box bay cao khỏi mặt đường khiến vật thể lệch tâm 3D `> 0,3 m` (lỗi `E2`) và cắt mất phần dưới của xe/người đi xe đạp.
- **Đề nghị:** Kiểm tra lại tham số hiệu chuẩn độ cao mặt đất / trục `z` của LiDAR (`ground_z` / `delta_z`) cho phiên thu dữ liệu `lo6` (nguyên nhân gốc: `cảm biến`), chạy kiểm tra `median(base − ground_z)` tự động trước khi bàn giao lô.
- **Đã làm:** Đã áp dụng `scripts/fix_lot.py --dz -0.45` cho toàn bộ `192` box vào `ket-qua/lo6_fixed.json` (`fix_log.csv` dòng 5). Sau sửa: `Car` đáy hạ từ `−1,23 m → −1,68 m` (`b−gz: +0,518 → +0,068 m`), `Cyclist` `b−gz: +0,555 → +0,105 m`, cờ `E2` giảm `135 → 73`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). Còn lại các cờ `E2` lẻ ở cự ly xa/làn xe đạp cao tương đương các lô sạch.
