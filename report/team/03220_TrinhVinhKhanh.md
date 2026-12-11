# Phiếu cá nhân · Day 25 · P2

- **Họ và tên:** Trịnh Vinh Khánh
- **MSSV:** 03220
- **Mã vai:** P2 Phụ trách script: batch_checks.py, fix lot.py
- **Lô giữ trên máy:** lo3

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Xây dựng và hoàn thiện `src/batch_checks.py`: triển khai các rule kiểm tra lô gồm L-Z, L-SIZE, L-XY, L-YAW; tổng hợp kết quả kiểm tra cho cả 6 lô; phối hợp P1 thống nhất ngưỡng và kế hoạch audit. | `src/batch_checks.py`, `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md` |
| T4 vòng 1 | Đọc báo cáo script cho **lo3**; xem các cảnh báo, đối chiếu kết quả và ghi nhận kết luận audit. | `ket-qua/batch_report.json`, `ket-qua/audit_log.csv` (pass=1) |
| T4 vòng 2 | Mở box và kiểm tra, xác nhận lỗi, thực hiện sửa cho **lo1 và lo2**; chỉ sửa sau khi đã kiểm tra box và xác định hướng sửa phù hợp. | `ket-qua/audit_log.csv` (pass=2), `ket-qua/fix_log.csv`, `ket-qua/lo1_fixed.json`, `ket-qua/lo2_fixed.json` |
| T4 vòng 3 | Xác minh sau sửa **lo6**; mở ít nhất 2 box khác nhau để kiểm tra kết quả, ghi nhận audit và chạy QC sau sửa. | `ket-qua/audit_log.csv` (pass=3), `ket-qua/batch_report_sau_sua.json` |
| Cả buổi | Phối hợp P1 thống nhất ngưỡng kiểm tra và kế hoạch audit; hoàn thiện script, ghi chú kết quả; chạy checkpoint script/audit, soát tệp đầu ra trước khi commit và push. | `src/batch_checks.py`, `ket-qua/script_note.md`, lịch sử commit |

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa đủ dữ liệu để kết luận frame đo mốc nào phù hợp. | Chưa có thông tin về frame đo mốc và kết quả đối chiếu T1 trong dữ liệu đã cung cấp. | Xem lại báo cáo T1, kiểm tra frame được chọn có mốc đo rõ ràng và đủ điều kiện đối chiếu hay không. |
| Lô của tôi ở vòng 1 · lo3 | Cần chú ý lỗi kích thước Car, kích thước Pedestrian và độ cao đáy Pedestrian. Cảnh báo yaw Cyclist cần kiểm tra bằng camera. | `L-SIZE`: Car có tỷ lệ đạt Table 4.3 là 60,9%; Pedestrian là 71,4%. `L-Z`: Pedestrian có sai lệch so với giá trị tham chiếu 0,270 m nhưng sai lệch so với mặt đất chỉ 0,005 m. `L-YAW`: 7/17 cặp Cyclist bị đánh dấu đảo hướng, tỷ lệ 41,2%. | Mở các box nghi vấn trên CVAT, đối chiếu camera và LiDAR. Đặc biệt cần xác minh cảnh báo yaw bằng ít nhất hai ảnh camera trước khi kết luận. |
| Lô của tôi ở vòng 2 · lo1, lo2 | Cả hai lô có cảnh báo về kích thước và vị trí tâm box Car/Cyclist. | `lo1`: `L-SIZE` Car đạt Table 4.3 chỉ 57,4%; `L-XY` Car lệch 0,205 m, Cyclist lệch 0,284 m. `lo2`: `L-SIZE` Car đạt 50,8%, Cyclist đạt 53,3%; `L-XY` Car lệch 0,465 m. | Kiểm tra box trên CVAT để xác định lỗi thực tế. Chỉ sửa khi camera và LiDAR xác nhận; ghi từng box đã mở vào `audit_log.csv`, từng phép sửa vào `fix_log.csv`. |
| Lô của tôi ở vòng 3 · lo6 | lo6 có vấn đề đáng chú ý về độ cao đáy box, kích thước Car/Pedestrian và vị trí tâm box Car. | `L-Z`: Car có median base Z = -1,23 m, lệch 0,51 m so với tham chiếu -1,74 m; Cyclist lệch 0,67 m; Pedestrian lệch 0,608 m. `L-SIZE`: Car đạt Table 4.3 là 53,1%, Pedestrian là 40%. `L-XY`: Car lệch 0,315 m. | Đối chiếu phiên bản sau sửa của lo6. Mở ít nhất hai box khác với các box đã sửa để xác minh. Chưa có số liệu sau sửa nên chưa thể kết luận bản sửa đạt yêu cầu. |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` đối với Pedestrian của lo3 là một cảnh báo nghi ngờ có thể không phản ánh lỗi thật. | Sai lệch median base Z so với tham chiếu là 0,270 m, nhưng sai lệch so với mặt đất chỉ 0,005 m. Hai chỉ số đưa ra tín hiệu khác nhau. | Kiểm tra trực quan box Pedestrian trên CVAT và đối chiếu camera/LiDAR. Chỉ xác nhận là cảnh báo nhầm sau khi có bằng chứng trực quan. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Chưa đủ dữ liệu để xác định một box cụ thể. | Chưa có `frame_id`, `box_id` hoặc ảnh CVAT ghi nhận một box ban đầu định giữ nhưng sau đó phát hiện cần sửa. | Chọn một box thực tế trong quá trình audit, ghi rõ frame và box ID, mô tả lỗi nhìn thấy và cập nhật `fix_log.csv` nếu thực hiện sửa. |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:**

Tôi nhận thấy không nên kết luận một cảnh báo là lỗi thật chỉ dựa trên một chỉ số tổng hợp của script. Ví dụ, ở lo3, Pedestrian có sai lệch so với giá trị tham chiếu nhưng lại gần với mặt đất cục bộ. Vì vậy, cần đối chiếu đồng thời camera, LiDAR và box 3D trước khi sửa. Tôi cũng chưa thể kết luận phép sửa thành công nếu chưa có chỉ số trước/sau và kết quả kiểm tra trên các box khác.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box chỉ ảnh hưởng đến một đối tượng cụ thể, còn lỗi cả lô là vấn đề có tính hệ thống, xuất hiện trên nhiều box hoặc thể hiện qua thống kê của cả lô. Ví dụ, lo6 có cảnh báo `L-Z`: median base Z của Car là -1,23 m, trong khi giá trị tham chiếu là -1,74 m, sai lệch 0,51 m. Đây là dấu hiệu cần kiểm tra ở cấp lô, không thể chỉ xử lý như một box đơn lẻ.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số mục tiêu được cải thiện, không làm các chỉ số liên quan xấu đi và các box khác cũng được xác minh là hợp lý. Nếu chỉ số xấu đi hoặc xuất hiện lỗi mới thì cần thử lại hoặc hoàn tác. Với lo6, số liệu trước sửa đã biết là Car có median base Z = -1,23 m và sai lệch so với tham chiếu là 0,51 m. Chưa có số liệu sau sửa nên chưa thể đưa ra kết luận giữ hay hoàn tác. Sau sửa cần so sánh lại chỉ số này và mở ít nhất hai box khác chưa được sửa để kiểm tra.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Không kết luận lô đạt QC theo yêu cầu lấy mẫu tối thiểu 8 box/lô khi chỉ có 7 box đủ điều kiện. Nhóm cần báo cáo rõ số box không đủ, xác định nguyên nhân và thống nhất phương án xử lý hoặc lấy bổ sung mẫu nếu có thể. Ghi quyết định và lý do trong `decision.md`; cập nhật kết quả chẩn đoán liên quan trong `diagnosis.json` và không tự tính 7 box là đã đáp ứng ngưỡng tối thiểu.