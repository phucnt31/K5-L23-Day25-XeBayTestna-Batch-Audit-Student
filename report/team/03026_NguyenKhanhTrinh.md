# Báo cáo cá nhân · Day 25 · P5

- **Họ và tên:** Nguyễn Khánh Trình
- **MSSV:** 03026
- **Mã vai:** P5, thành viên thứ 5 (nhắc giờ, điều phối đổi vòng, kiểm tên tệp và rò rỉ dữ liệu, slide `present.pdf`, `group_report.md`)
- **Lô giữ trên máy:** lo6

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Cùng P4 đo mốc trên frame Day 24 `<sSSfII>`: pre-label PointPillars, sửa 10 box đầu theo `pp_id`, 3 lệnh `cost`, `checks.py` Day 24. Viết `src/p5_t1_table.py` để tự điền bảng công sửa | `ket-qua/prelabel_report.md`, `src/p5_t1_table.py` |
| T4 vòng 1 | Đọc báo cáo script cho **lo6** | `ket-qua/batch_report.json`, `ket-qua/audit_log.csv` (pass=1) |
| T4 vòng 2 | Mở box và sửa **lo5** (ngồi máy P4) | `ket-qua/audit_log.csv` (pass=2), `ket-qua/fix_log.csv`, `ket-qua/lo5_fixed.json` |
| T4 vòng 3 | Xác minh sau sửa **lo4** (ngồi máy P3) | `ket-qua/audit_log.csv` (pass=3), `ket-qua/batch_report_sau_sua.json` |
| Cả buổi | Nhắc giờ theo `docs/lab/timer-lab-25.html`, gọi đổi vòng 16:10 và 16:30, soát tên tệp và rò rỉ trước mỗi push (`python -m labkit --checkpoint …`) | lịch sử commit |
| T7–T8 | Làm 5 slide và báo cáo nhóm | `ket-qua/present.pdf`, `report/team/group_report.md` |

## Phiếu cá nhân

<!-- Điền trong lúc làm, TRƯỚC khi coach công bố đáp án ở T7. -->

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Vòng 1 · lo6 | | | |
| Vòng 2 · lo5 | | | |
| Vòng 3 · lo4 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): <…>

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: <…>

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

<…>

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

<…>

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

<…>
