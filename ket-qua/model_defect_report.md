# Báo cáo lỗi model · Nhóm <mã>

<!-- Người viết: P3. Các khối "<!-- ... -->" là hướng dẫn, xoá trước khi khoá bài lock-d25. -->

## 1. Tóm tắt

<!-- 3–5 câu, câu nào cũng có số. Lấy từ diagnosis.json, fix_log.csv, batch_report_sau_sua.json.
Ví dụ dạng câu: "lo<n>: <L-*> trên <class>, trung vị <chỉ số> = <số> so với <số> ở các lô khác; đã sửa <param>=<value>, chỉ số sau sửa <số>." -->

<3–5 câu: batch nào hỏng, kiểu lỗi, mức độ, đã sửa gì>

## 2. Lỗi theo class × khoảng cách × batch

<!-- Sinh bảng này trên máy chung (sau T3 và khi audit_log.csv đã đủ dòng), rồi dán đè vào đây:
python src/p3_report.py table data --flags ket-qua/flags.csv --audit ket-qua/audit_log.csv
Ô = box có cờ script / tổng box; "mở a, sai b" = số box đã mở và số box xác nhận có mã E. -->

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| | | | | | |

<!-- Thêm một câu đọc bảng: lỗi dồn ở class/khoảng cách nào, có lặp giống nhau ở mọi lô không
(lặp ở mọi lô → lỗi của model, lô vẫn Release; chỉ một lô → lỗi cả lô của lô đó). -->

## 3. Nguyên nhân gốc

<!-- Một dòng cho mỗi lô có lỗi cả lô hoặc Hold/Rework. Nguyên nhân chỉ được là: nhãn / model / cảm biến / quy trình.
Phải khớp root_cause trong diagnosis.json. Bằng chứng: số trong batch_report.json + dòng audit_log.csv. -->

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| | | |

## 4. So với Day 24

<!-- Rubric chấm "đối chiếu đúng ít nhất hai điểm yếu của nhóm ở Day 24" (2 điểm).
Lấy hai điểm yếu từ checks.py / báo cáo Day 24 của nhóm, và số đo từ T1 (prelabel_report.md):
- Điểm yếu 1 ở Day 24: <...> → ở pre-label hôm nay: <giống / khác, số>
- Điểm yếu 2 ở Day 24: <...> → ở pre-label hôm nay: <giống / khác, số> -->

<Lỗi người gán ở Day 24 khác lỗi model ở đây thế nào; kiểu lỗi nào giống nhau>

## 5. Chưa xem

<!-- Ghi trung thực: lô/class/khoảng cách chưa mở box nào (đọc từ bảng mục 2, ô không có "mở"),
và lý do (hết ngân sách, ít box, ...). Đây cũng là nguồn cho "điều tôi bỏ sót" ở slide 4. -->

<Batch, class, khoảng cách hoặc kiểu lỗi nhóm chưa xem, và vì sao>
