# Báo cáo cá nhân · Day 25 · P4

- **Họ và tên:** Trần Ngọc Quân
- **MSSV:** 03250
- **Mã vai:** P4, phụ trách QC (`qc.csv` ≥ 60 box, đồng chốt `decision.md`) và dẫn chặng T1 (`prelabel_report.md`)
- **Lô giữ trên máy:** lo5

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Chủ trì đo mốc đối chiếu trên frame Day 24 (`s01f58`), xử lý 10 box đầu (`p1`–`p10`), chạy 3 lệnh `cost` và hoàn thiện `prelabel_report.md` | `ket-qua/prelabel_report.md` |
| T4 vòng 1 | Đọc báo cáo script và phân tích số liệu cho **lo5** (tạm nhận định `L-NONE`, bàn giao 3 box cho P5) | `ket-qua/batch_report.json` |
| T4 vòng 2 | Sửa **lo4** (`L-SIZE` trên `Car`: `--scale-l/w/h 1.16 --keep-base`, dựa trên 3 box P3 đã xác nhận ở V1) | `ket-qua/fix_log.csv` (dòng 4), `ket-qua/lo4_fixed.json` |
| T4 vòng 3 | Mở 2 box khác xác minh sau sửa **lo3** (`s04f59:p14`, `s03f14:p17`) trên máy P2 | `ket-qua/audit_log.csv` (dòng 16–17), `ket-qua/batch_report_sau_sua.json` |
| T6 | Rút mẫu QC 60 box (`seed="XeBayTestna"`), chấm 12 box của **lo5**, tổng hợp `qc.csv` & đồng chốt `decision.md` | `ket-qua/qc.csv`, `ket-qua/decision.md` |

Ngân sách cuối buổi: **26/40 lượt** (`P4` mở **2** lượt xác minh ở Vòng 3 `lo3`; không mở trùng ở `lo4` do P3 đã xác nhận 3/3 box theo `thay đổi 11:37`).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | Sửa pre-label tiết kiệm **66,2%** công so với vẽ từ đầu (`12,5` vs `37,0` công) | Xử lý 10 box đầu (`p1`–`p10`): giữ 6 (`p1`–`p5`, `p7`), sửa 3 (`p6/p8/p9`), xóa 1 box ma `p10` (`b−gz=−0,87 m`) → tốn `1,8` công, còn `10,7` công vs Day 24 v1. `checks.py` bắt `p36` (`E2+E3`), bỏ sót box ma `p34` (`score=0,287`). | Ghi rõ 3 box tin (`p1, p2, p3`) & 3 box không tin (`p18, p34, p36`) vào `prelabel_report.md` |
| Vòng 1 · lo5 | Nhận định **`L-NONE`** (sạch ở `Car` và `Cyclist`; chỉ có nhiễu `E2`/`E3` rải rác trên `Pedestrian` `n=10`) | `Car` (`n=123`) `4,12×1,74×1,50 m` (69% Bảng 4.3, `0` `E3`), `b−gz=+0,143 m`; `Cyclist` (`n=49`) `94%` Bảng 4.3, ngược hướng `13%` (thấp nhất 6 lô); `Pedestrian` dao động hai chiều (`−0,455` đến `+1,065 m`). | Bàn giao 3 box (`s05f19:p17`, `s01f18:p21`, `s01f40:p21`) cho P5 mở xác nhận ở Vòng 2 |
| Vòng 2 · lo4 | Sửa **`lo4`** (`L-SIZE` trên `135` box `Car`) bằng `--scale-l/w/h 1.16 --keep-base` → `lo4_fixed.json` | Đáy `Car` `lo4` gốc đã sát đất (`−1,70 m`, đỉnh thấp `−0,414 m`), nên bắt buộc dùng `--keep-base`. Sau sửa: trung vị `Car` tăng `3,54×1,49×1,27 → 4,11×1,72×1,48 m`, tỉ lệ Bảng 4.3 `0% → 53%`, cờ `E3` giảm `48 → 1`. | Bàn giao P5 mở 2 box khác (`s02f06:p12`, `s03f52:p13`) xác minh ở Vòng 3 |
| Vòng 3 · lo3 | Xác nhận phép sửa **`lo3`** (`--class Cyclist --dyaw 3.1416`) đạt yêu cầu → giữ `lo3_fixed.json` | Mở 2 box khác Vòng 2: `s04f59:p14` (`yaw 2° → 182°`, khớp đúng hướng chạy sang trái trên `cam06`) và `s03f14:p17` (`yaw 193° → 13°`, cùng chiều `Car` lân cận `10°`, lệch chỉ `3°`). `batch_report_sau_sua.json` hết cờ `L-YAW`. | Chuyển sang rút mẫu QC 60 box (`seed="XeBayTestna"`) |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ `E2`/`L-Z` và `L-SIZE` trên `Pedestrian` ở `lo5` (`n=10`) ở phiên bản ngưỡng đầu | Đáy tuyệt đối của `Pedestrian` (`−1,33 m`) nằm trong `±0,20 m` so với `REF_BASE` (`−1,46 m`), còn `b−gz` dao động hai chiều (`4` âm, `6` dương) do người đi bộ trên vỉa hè, khác hẳn dịch đồng loạt như `lo6`. | Đã loại bỏ cảnh báo nhầm sau khi nâng ngưỡng cỡ mẫu lên `n ≥ 15` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s01f58:p9` (T1, Cyclist, `pp_score = 0,777`, `38,7 m`) | Điểm tin cậy khá cao (`0,777`) và hình dáng trên Top view ổn, nhưng kiểm tra `b−gz = −0,57 m` phát hiện box bị chìm sâu dưới mặt đất và lệch tâm `0,60 m` so với Day 24 v1. | Đã nâng `+0,60 m` trong `local/t1_final.csv` |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): Khi sửa `lo4`, ban đầu định scale thuần túy (làm tụt đáy `−0,10 m`), sau khi kiểm tra thấy đáy `Car` `lo4` đã nằm chuẩn ở `−1,70 m` nên đổi sang dùng `--keep-base` để giữ nguyên mặt đáy; đồng thời giữ `lo5` là `L-NONE` thay vì sửa oan `Pedestrian`.

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Mẫu QC của `lo5` có `3/12` (`25%`) box `E6` ít điểm LiDAR (sát ngưỡng `30%` của `qc_sample.py summary`), cần lưu ý đối chiếu thêm ở T7 nếu đó là box ma ở khoảng cách trung bình.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (`E1–E8`) xuất hiện rải rác trên từng vật thể riêng lẻ (như 1 box `Pedestrian` hơi dài `s01f18:p21` ở `lo5`) và không làm lô hỏng; còn lỗi cả lô (`L-*`) là cùng một kiểu sai lệch lặp đồng nhất trên cả class hoặc toàn lô, nổi bật so với mặt bằng các lô còn lại và sửa được bằng một phép biến đổi chung. Ví dụ: `lo3` mắc **`L-YAW`** trên `Cyclist` — `batch_report.json` cho thấy `7/17` (`41,2%`) cặp `Cyclist–Car ≤ 8 m` ngược hướng (`> 135°`, trung vị `107,9°`, cao vượt trội so với `lo5` `13%` và `lo4` `20%`), và kiểm tra ảnh camera `cam08`/`cam06` xác nhận `3/3` box quay ngược `180°`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số sau sửa tiến sát tham chiếu/các lô sạch, không làm xấu đi class khác và các box kiểm chứng độc lập đều tốt hơn; nếu tệ đi phải hoàn tác ngay. Ví dụ ở `lo4` (`fix_log.csv` dòng 4, `--class Car --scale-l/w/h 1.16 --keep-base`): trung vị kích thước `Car` tăng từ **`3,54 × 1,49 × 1,27 m` → `4,11 × 1,72 × 1,48 m`**, tỉ lệ trong Bảng 4.3 tăng **`0% → 53%`**, cờ `E3` giảm **`48 → 1`** (`batch_report_sau_sua.json` về `L-NONE`). Xác minh trên 2 box khác (`s02f06:p12` và `s03f52:p13`, `audit_log.csv` dòng 18–19): điểm LiDAR trong box tăng `216 → 660` và `251 → 1.282`, đều hết cờ `E3`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **Hold** và giữ nguyên **Hold** đến lúc nộp. Khi rút mẫu QC, `qc_sample.py draw` sẽ lấy hết cả 7 box của lô đó và bù từ các lô khác cho đủ 60; nhóm xem đủ 7 box, ghi thêm trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng `"root_cause"` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong `ket-qua/diagnosis.json`, và ghi lý do cùng seed rút mẫu trong `ket-qua/decision.md`.
