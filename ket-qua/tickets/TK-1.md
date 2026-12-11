# TK-1 · Lỗi dịch ngang toàn lô (L-XY) tại lo1

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ 220 box (3 class `Car`, `Cyclist`, `Pedestrian`) ở `lo1` bị dịch ngang khoảng `(+0,35; −0,35) m` so với cụm điểm LiDAR thực tế, làm phát sinh `18` cờ `E6` (< 5 điểm trong box, cao nhất 6 lô) và đẩy độ lệch tâm trung vị vượt ngưỡng `0,20 m` trên cả `Car` (`0,205 m`) lẫn `Cyclist` (`0,284 m`).
- **Bằng chứng:** `batch_report.json` (`batch_rule_xy`: `Car n=141, valid=123, dx=−0,198, dy=+0,053, offset=0,205 m`; `Cyclist n=69, valid=64, dx=−0,174, dy=+0,225, offset=0,284 m`); `flags.csv` (`18` cờ `E6`, `90` cờ `E2`); `audit_log.csv` dòng 5–7 (Vòng 2 `P2` mở 3/3 box xác nhận lệch Top view `E7`) và dòng 8–9 (Vòng 3 `P3` xác minh sau sửa điểm trong box tăng gấp 2,5 lần).
- **Ví dụ:** `s01f29:p11` (`pp_id=518`, Car), `s01f29:p27` (`pp_id=900`, Car), `s01f29:p37` (`pp_id=339`, Cyclist); xác minh sau sửa: `s01f59:p10` (`pp_id=603`), `s01f59:p32` (`pp_id=108`).
- **Tác động:** Ảnh hưởng toàn bộ `220` box (`141` Car, `69` Cyclist, `9` Pedestrian trong bán kính `50 m`). Nếu Release bản gốc, đa số box lệch tâm `> 0,3 m` (lỗi `E7`), làm tụt mạnh IoU BEV và tăng vọt công sửa thủ công.
- **Đề nghị:** Đội pipeline/model kiểm tra lại phép biến đổi ngoại tham chiếu / bù tịnh tiến `(x, y)` khi xuất pre-label cho `lo1` (nguyên nhân gốc: `quy trình`), thêm kiểm tra tự động độ lệch tâm `Cyclist` `> 0,20 m` trước khi bàn giao lô.
- **Đã làm:** Đã áp dụng `scripts/fix_lot.py --dx -0.35 --dy 0.35` cho toàn bộ `220` box vào `ket-qua/lo1_fixed.json` (`fix_log.csv` dòng 2). Sau sửa: `Car` lệch tâm giảm `0,205 → 0,109 m`, `Cyclist` giảm `0,284 → 0,024 m`, cờ `E6` giảm `18 → 5`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). Còn lại 5 cờ `E6` lẻ ở cự ly xa/bị che.
