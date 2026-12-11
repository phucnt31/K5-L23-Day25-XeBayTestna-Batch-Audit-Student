# Báo cáo cá nhân · Day 25 · P3

- **Họ và tên:** Hoàng Hải Đăng
- **MSSV:** 03189
- **Mã vai:** P3, phụ trách nhật ký (nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi)
- **Lô giữ trên máy:** lo4

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Đo mốc trên frame Day 24 | `ket-qua/prelabel_report.md` |
| T4 vòng 1 | Đọc báo cáo script cho **lo4** | `ket-qua/batch_report.json`, `ket-qua/audit_log.csv` (pass=1) |
| T4 vòng 2 | Mở box và sửa **lo3** (ngồi máy P2) | `ket-qua/audit_log.csv` (pass=2), `ket-qua/fix_log.csv`, `ket-qua/lo3_fixed.json` |
| T4 vòng 3 | Xác minh sau sửa **lo1, lo2** (máy chung P1) | `ket-qua/audit_log.csv` (pass=3), `ket-qua/batch_report_sau_sua.json` |
| Cả buổi | Ghi nhật ký mở box của cả nhóm, giữ ngân sách 40 lượt | `ket-qua/audit_log.csv`, `python scripts/audit_report.py ket-qua/audit_log.csv` |
| T5 | Báo cáo lỗi model và ≥ 3 phiếu lỗi | `ket-qua/model_defect_report.md`, `ket-qua/tickets/TK-*.md` |
| Công cụ | Viết `src/p3_report.py`: bảng class × khoảng cách × lô, đối chiếu ngân sách với kế hoạch, nháp phiếu lỗi từ số liệu | `src/p3_report.py` |

Ngân sách cuối buổi: <số>/40 lượt (P3 mở <số> lượt).

## Phiếu cá nhân

<!-- Điền trong lúc làm, TRƯỚC khi coach công bố đáp án ở T7. -->

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Vòng 1 · lo4 | `L-SIZE` trên Car, đã xác nhận 3/3 box mở trong CVAT (pp_id 156, 419, 883: điểm LiDAR tràn ra ngoài box). Box nhỏ cả 3 chiều, hệ số ≈ 0,87. Cyclist có thể `L-Z` | Car lo4 trung vị 3,54 × 1,49 × 1,27 m, 0% trong Bảng 4.3 (n = 135); các lô khác ≈ 4,0 × 1,73 × 1,50 m. 49 cờ E3 ở lo4 so với 2–10 ở lô khác. Đáy Cyclist −1,14 m (n = 30) so với tham chiếu −1,56 m, nhưng lo1 cũng −1,18 m | Mở tối đa 3 box Car để so kích thước với point cloud. Đối chiếu Cyclist với lo1 để biết là lỗi lô hay lỗi model. Báo P2: rule starter bỏ sót L-SIZE |
| Vòng 2 · lo3 | | | |
| Vòng 3 · lo1, lo2 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` của script starter ở lo3 nhiều khả năng là nhầm | Cờ bật chỉ vì Pedestrian lo3 (n = 7) có đáy −1,73 m so với tham chiếu −1,46 m, nhưng so với mặt đất quanh box thì đáy chỉ lệch +0,005 m. Car và Cyclist lo3 đáy sát đất (+0,05 / +0,07 m) | Đề nghị P2 đổi rule: so đáy box với `ctx.ground_z` thay vì mốc cố định, và bỏ qua class có < 10 box |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): <…>

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: <…>

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (E1–E8) chỉ nằm ở vài box rời rạc, model nào cũng có, nên ghi vào phiếu lỗi và lô vẫn có thể Release. Lỗi cả lô là cùng một độ lệch lặp trên gần như mọi box của một class trong một lô, và lệch rõ so với các lô khác của cùng model. Vì vậy chỉ cần một phép biến đổi chung là sửa được cả lô. Ví dụ ở nhóm tôi: lô <lo?> bị `<L-?>`, <class> có trung vị <chỉ số, ví dụ độ cao đáy box z − h/2> = <số> m, trong khi các lô khác ≈ <số> m và giá trị tham chiếu là <số> m (<n> box, `batch_report.json`). Ai chạy lại `python src/batch_checks.py data --out ket-qua/batch_report.json` cũng ra cùng số này.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Tôi giữ phép sửa khi chỉ số của lô về gần các lô khác và gần mức tham chiếu, đồng thời không làm xấu đi class khác. Nếu chỉ số tệ hơn thì hoàn tác. Với <lo?>, `fix_log.csv` ghi <param>=<value>: <chỉ số> từ <trước> xuống <sau> (`batch_report_sau_sua.json`). Để xác minh, tôi mở lại <≥ 2> box **không** dùng để đo tham số (<frame:p?>, <frame:p?>), ghi `opened=Y` trong `audit_log.csv`, và thấy <kết quả, ví dụ đáy box sát mặt đất trong 0,1 m>.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **Hold** và giữ Hold đến lúc nộp. Lệnh rút mẫu lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60. Nhóm xem hết, rồi ghi `qc_shortfall` cho lô này trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` vì Hold bắt buộc có nguyên nhân gốc. Lý do và seed rút mẫu ghi trong `ket-qua/decision.md`.
