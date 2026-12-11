# TK-3 · Lỗi co nhỏ kích thước hàng loạt trên class Car (L-SIZE) tại lo4

- **Mã:** TK-3
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** Toàn bộ `135` box `Car` ở `lo4` bị thu nhỏ đồng đều khoảng `0,86×` theo cả 3 chiều (giữ nguyên đáy box), khiến trung vị kích thước tụt xuống `3,54 × 1,49 × 1,27 m` (so với `~4,03 × 1,73 × 1,50 m` ở các lô khác), `0/135 (0%)` nằm trong Bảng 4.3 và phát sinh `48` cờ `E3` (`35,6%`).
- **Bằng chứng:** `batch_report.json` (`batch_rule_size`: `Car n=135, median_lwh=3,540×1,486×1,274 m, table_4_3_valid_rate=0,0, e3_count=48, e3_rate=0,356`); `flags.csv` (`48` cờ `E3` trên `Car` ở `lo4` so với `0–1` ở các lô khác); `audit_log.csv` dòng 2–4 (Vòng 1 `P3` mở 3/3 box `Car` trên CVAT thấy điểm LiDAR tràn ra ngoài 3 chiều của box) và dòng 18–19 (Vòng 3 `P5` xác minh sau sửa số điểm trong box tăng gấp 3–5 lần và hết cờ `E3`).
- **Ví dụ:** `s04f07:p6` (`pp_id=156`, Car), `s05f09:p5` (`pp_id=419`, Car), `s04f27:p2` (`pp_id=883`, Car); xác minh sau sửa: `s02f06:p12` (`pp_id=726`), `s03f52:p13` (`pp_id=499`).
- **Tác động:** Ảnh hưởng toàn bộ `135` box `Car` (`79,4%` tổng số box của `lo4`). Nếu Release bản gốc, gần như mọi xe hơi đều lệch cạnh `> 0,2 m` (lỗi `E3`) và mất biên an toàn khi lập kế hoạch tránh va chạm.
- **Đề nghị:** Đội pipeline/model kiểm tra lại bước hậu xử lý/scale kích thước theo class `Car` trước khi xuất pre-label (nguyên nhân gốc: `quy trình`), bổ sung chốt kiểm tra tỉ lệ Bảng 4.3 và `e3_rate` theo từng class.
- **Đã làm:** Đã áp dụng `scripts/fix_lot.py --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` cho `135` box `Car` vào `ket-qua/lo4_fixed.json` (`fix_log.csv` dòng 4). Sau sửa: trung vị `Car` tăng lên `4,11 × 1,72 × 1,48 m`, tỉ lệ trong Bảng 4.3 tăng `0% → 53%`, cờ `E3` giảm `48 → 1`, `batch_report_sau_sua.json` sạch cờ (`L-NONE`).
