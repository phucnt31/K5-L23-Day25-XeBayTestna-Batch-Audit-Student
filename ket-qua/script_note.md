# Ghi chú script · Nhóm XeBayTestna

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

Script sử dụng các quy tắc `batch_rule_*` để phát hiện dấu hiệu bất thường theo từng lot và class:

- **L-Z – Sai lệch chiều cao:** Tính median đáy box (`z - h/2`) theo từng class, so sánh với giá trị tham chiếu VF và mặt đất ước lượng từ LiDAR. Cảnh báo khi một trong hai độ lệch vượt 0.20 m. Chỉ đánh giá class có ít nhất 5 box.

- **L-SIZE – Sai lệch kích thước:** Tính median length, width, height và tỷ lệ box nằm trong giới hạn Table 4.3. Cảnh báo khi tỷ lệ đạt Table 4.3 dưới 75% hoặc tỷ lệ box vi phạm E3 vượt 20%. Chỉ đánh giá class có ít nhất 5 box.

- **L-XY – Sai lệch vị trí ngang:** So sánh tâm box với centroid điểm LiDAR nằm bên trong box. Cảnh báo khi độ lệch tổng hợp từ median dx và median dy vượt 0.20 m. Cần ít nhất 10 box trong class và ít nhất 10 điểm LiDAR hợp lệ trong mỗi box được tính.

- **L-YAW – Hướng quay Cyclist bất thường:** So sánh yaw của Cyclist với Car gần nhất trong cùng frame, trong bán kính 8 m. Một cặp được xem là ngược hướng khi chênh lệch góc lớn hơn 135°. Cảnh báo khi có ít nhất 5 cặp hợp lệ và tỷ lệ cặp ngược hướng vượt 40%. Đây chỉ là cảnh báo ứng viên, bắt buộc kiểm tra ít nhất 2 ảnh camera và so sánh với các lot khác.

Kết quả batch:
- **lo1:** L-Z, L-SIZE, L-XY.
- **lo2:** L-SIZE, L-XY.
- **lo3:** L-Z, L-SIZE, L-YAW.
- **lo4:** L-Z, L-SIZE.
- **lo5:** L-Z, L-SIZE.
- **lo6:** L-Z, L-SIZE, L-XY.

Một số kết quả đáng chú ý:
- lo6 có sai lệch đáy box lớn ở cả Car, Cyclist và Pedestrian; độ lệch median so với tham chiếu lần lượt là 0.510 m, 0.670 m và 0.608 m.
- lo4 có tỷ lệ Car đạt Table 4.3 bằng 0%, median kích thước 3.54 × 1.486 × 1.274 m.
- lo2 có tỷ lệ Cyclist đạt Table 4.3 là 53.3%, tỷ lệ E3 là 26.7%.
- lo3 có 7/17 cặp Cyclist–Car bị đánh giá ngược hướng, tương ứng 41.2%.

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

Kết quả script cho thấy một số cảnh báo cần được kiểm tra trực quan trước khi kết luận là lỗi annotation:

- **lo1 – L-Z:** Pedestrian có sai lệch so với đáy tham chiếu 0.320 m, nhưng độ lệch giữa đáy box và mặt đất LiDAR chỉ 0.125 m. Hai tín hiệu không đồng thuận, nên cần kiểm tra ảnh và mặt đất tại vị trí box trước khi kết luận.
- **lo3 – L-Z:** Pedestrian lệch tham chiếu 0.270 m, nhưng độ lệch so với mặt đất LiDAR chỉ 0.005 m. Đây là trường hợp cần xác minh vì box có thể phù hợp với mặt đất cục bộ dù khác giá trị tham chiếu.
- **lo3 – L-YAW:** Tỷ lệ Cyclist ngược hướng là 41.2%, chỉ cao hơn ngưỡng 40%. Cần xem ít nhất 2 ảnh camera để xác nhận hướng thực tế; quan hệ yaw với Car gần nhất không đủ để kết luận box sai.
- **lo5 – L-Z:** Pedestrian có độ lệch với mặt đất LiDAR 0.494 m, trong khi sai lệch với tham chiếu chỉ 0.127 m. Cần kiểm tra xem ước lượng ground có bị ảnh hưởng bởi địa hình hoặc điểm LiDAR lân cận hay không.

Các trường hợp trên là cảnh báo cần xác minh, chưa được xác nhận là cảnh báo nhầm nếu chưa đối chiếu box trên CVAT.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

Script chỉ đánh giá các chỉ số hình học và thống kê, không thể tự xác nhận hoàn toàn:
- Box có bao khớp vật thể trên ảnh camera hay không.
- Box có bị lệch khỏi vật thể, bao thiếu hoặc bao thừa vật thể hay không.
- Yaw của Cyclist có đúng với hướng di chuyển thực tế hay không.
- Điểm LiDAR nằm trong box có thực sự thuộc vật thể đó hay không.
- Một cảnh báo là lỗi annotation thật hay do đặc điểm riêng của vật thể, góc nhìn hoặc điều kiện LiDAR.

Nhóm bù bằng kiểm tra thủ công trên CVAT:
1. Chọn box nghi ngờ từ `flags.csv` và các lot có cảnh báo trong `batch_report.json`.
2. Mở box, đối chiếu ảnh camera và dữ liệu LiDAR.
3. Ghi nhận box đã kiểm tra và kết quả vào `audit_log.csv`, đánh dấu `opened=Y`.
4. Nếu phát hiện lỗi, thực hiện sửa theo quy trình T4 và ghi thao tác vào `fix_log.csv`.
5. Sau khi sửa, mở ít nhất 2 box khác để xác minh kết quả và ghi nhận vào audit log.

**Kết luận:** Batch check được sử dụng để khoanh vùng lot, class và box cần ưu tiên kiểm tra. Quyết định box đúng hay sai và việc sửa annotation vẫn cần xác minh trực quan trên CVAT.