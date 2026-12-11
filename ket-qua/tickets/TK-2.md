# TK-2 · Lỗi ngược hướng 180° trên toàn bộ class Cyclist (L-YAW) tại lo3

- **Mã:** TK-2
- **Batch:** lo3
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Toàn bộ `38` box `Cyclist` ở `lo3` bị lật ngược hướng `180°` so với chiều di chuyển thực tế (trong khi `138` box `Car` cùng lô vẫn đúng hướng), làm `7/17` (`41,2%`) cặp `Cyclist–Car ≤ 8 m` bị lệch hướng `> 135°` với trung vị chênh góc `107,9°`.
- **Bằng chứng:** `batch_report.json` (`batch_rule_yaw`: `n_pairs=17, reversed_pairs=7, reversed_rate=0,412, median_angle_difference_deg=107,89°`); `audit_log.csv` dòng 13–15 (Vòng 2 `P3` đối chiếu ảnh camera `s03f45/cam08` và `s04f59/cam06`: cả 3/3 xe đạp/xe máy đều đi sang trái nhưng mũi tên box chỉ sang phải ngược `180°`) và dòng 16–17 (Vòng 3 `P4` xác minh sau xoay khớp đúng hướng trên `cam06` và cùng chiều `Car` lân cận).
- **Ví dụ:** `s03f45:p2` (`pp_id=277`, Cyclist), `s03f45:p34` (`pp_id=565`, Cyclist), `s04f59:p9` (`pp_id=49`, Cyclist); xác minh sau sửa: `s04f59:p14` (`pp_id=817`), `s03f14:p17` (`pp_id=101`).
- **Tác động:** Ảnh hưởng toàn bộ `38` box `Cyclist` của `lo3` (100% class `Cyclist` mắc lỗi nặng `E1`). Nếu Release bản gốc, mô hình dự đoán quỹ đạo xe tự hành sẽ ước lượng sai hoàn toàn chiều chuyển động của người đi xe đạp/xe máy.
- **Đề nghị:** Đội model kiểm tra lại quy ước góc `yaw` (`±π`) cho nhánh đầu ra class `Cyclist` ở bước hậu xử lý (nguyên nhân gốc: `model`), bổ sung kiểm tra tự động tỉ lệ `Cyclist` ngược chiều dòng `Car` lân cận.
- **Đã làm:** Đã áp dụng `scripts/fix_lot.py --class Cyclist --dyaw 3.1416` cho `38` box `Cyclist` vào `ket-qua/lo3_fixed.json` (`fix_log.csv` dòng 3). Sau sửa: tỉ lệ ngược hướng giảm từ `7/17 (41,2%)` xuống `3/17 (17,6%)`, trung vị chênh góc giảm `107,9° → 72,1°`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`). Còn lại các lỗi lẻ thông thường của model ở cự ly xa.
