# Báo cáo cá nhân · Day 25 · P2

- **Họ và tên:** Trịnh Vinh Khánh
- **MSSV:** 03220
- **Mã vai:** P2, phụ trách script (`src/batch_checks.py`, `scripts/fix_lot.py`, `batch_report.json`, `script_note.md`)
- **Lô giữ trên máy:** lo3

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T3 | Xây dựng & hiệu chỉnh `src/batch_checks.py` (`batch_rule_base`, `batch_rule_size`, `batch_rule_xy`, `batch_rule_yaw`), xuất `batch_report.json`, `flags.csv`, viết `script_note.md` | `src/batch_checks.py`, `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md` |
| T4 vòng 1 | Đọc báo cáo script cho **lo3**, phát hiện ứng viên `L-YAW` trên `Cyclist` (`7/17 = 41,2%`) và chỉ ra cảnh báo nhầm `L-Z` trên `Pedestrian` | `ket-qua/batch_report.json` |
| T4 vòng 2 | Mở 6 box cho **lo1 và lo2** trên máy P1; xác nhận & sửa **`lo1`** (`L-XY`, `dx=−0,35, dy=+0,35`), xác nhận **`lo2`** là `L-NONE` (không sửa) | `ket-qua/audit_log.csv` (dòng 5–7, 10–12), `ket-qua/fix_log.csv`, `ket-qua/lo1_fixed.json` |
| T4 vòng 3 | Mở 2 box khác xác minh sau sửa **lo6** (`s01f56:p11`, `s03f57:p22`) trên máy P5 | `ket-qua/audit_log.csv` (dòng 26–27), `ket-qua/batch_report_sau_sua.json` |
| T6 | Chấm 9 box QC của **lo3** trên bản đã sửa `lo3_fixed.json` (`0/9` lỗi chính/nặng) | `ket-qua/qc.csv` |

Ngân sách cuối buổi: **26/40 lượt** (`P2` mở **8** lượt: 3 ở `lo1`, 3 ở `lo2`, 2 xác minh ở `lo6`).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | Pre-label tiết kiệm `66,2%` công (`12,5` vs `37,0` công Day 24 v1) | Trên `s01f58`, 17/40 box dùng được ngay (`score ≥ 0,85`), 18 box phải sửa (chủ yếu `E2`), 5 box thừa (`p10, p18, p34…`), 2 vật bỏ sót. | Tập trung viết quy tắc cấp lô bắt `L-Z`, `L-SIZE`, `L-XY`, `L-YAW` |
| Vòng 1 · lo3 | Nghi **`L-YAW`** trên `Cyclist` (`41,2%` ngược hướng); cảnh báo `L-Z` trên `Pedestrian` là nhầm | `L-YAW`: `7/17` cặp `Cyclist–Car ≤ 8 m` lệch `> 135°` (trung vị `107,9°`). `Pedestrian` (`n=7`) lệch tham chiếu `0,270 m` nhưng sát mặt đất (`b−gz = +0,005 m`). | Bàn giao P3 mở ảnh camera `Cyclist` ở Vòng 2 để xác nhận ngược `180°` |
| Vòng 2 · lo1, lo2 | **`lo1` = `L-XY`** toàn lô → đã sửa `dx = −0,35, dy = +0,35` (`lo1_fixed.json`); **`lo2` = `L-NONE`** (giữ nguyên) | `lo1`: mở 3/3 box (`s01f29:p11, p27, p37`) Top view lệch `(+x, −y) ~0,35 m`; sau sửa `Cyclist` offset giảm `0,284 → 0,024 m`, `E6` giảm `18 → 5`. `lo2`: `cam07` `s01f44:p23` đúng hướng, `s01f05:p3` là xe đạp đỗ không người, `s01f44:p29` chỉ là lỗi lẻ `E1`. | Hiệu chỉnh `batch_rule_xy` & `batch_rule_size` để hết cảnh báo nhầm ở `lo2`; bàn giao `lo1` cho P3 xác minh Vòng 3 |
| Vòng 3 · lo6 | Xác nhận phép sửa **`lo6`** (`dz = −0,45 m`) đạt yêu cầu → giữ bản sửa | Mở 2 box khác Vòng 2 (`s01f56:p11` Car: `b−gz +0,476 → +0,026 m`, điểm `1.139 → 1.362`; `s03f57:p22` Cyclist: `+0,532 → +0,082 m`), cả hai đều hết cờ `E2` và `batch_report_sau_sua.json` sạch cờ. | Chốt giữ `lo6_fixed.json` và chuyển sang QC |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` trên `Pedestrian` ở `lo3` (`n=7`) và `L-XY` trên `Car` ở `lo2` (`0,465 m`) | `Pedestrian` `lo3` lệch tham chiếu `0,270 m` nhưng `b−gz = +0,005 m`; `Car` `lo2` lệch tâm LiDAR một mặt (self-occlusion) trong khi `Cyclist` `lo2` chỉ lệch `0,079 m`. | Đã siết ngưỡng trong `src/batch_checks.py` (`n ≥ 15`, đồng thuận `REF` + `ground_z`, yêu cầu `Cyclist` lệch `> 0,20 m`) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo2 s01f44:p29` (Car, `dist=8,9 m`, `958` điểm, 0 cờ script) | Không có cờ `E2/E3/E6` nên ban đầu định bỏ qua là sạch, nhưng xem `cam01` thấy đuôi xe Mercedes trắng đi xuôi trong khi `yaw=179°` ngược hướng (`E1` lẻ). | Ghi nhận lỗi lẻ `E1` vào `audit_log.csv` (dòng 10), không báo oan cả lô `lo2` |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): Đổi nhận định `lo2` từ nghi `L-XY`/`L-SIZE` (do ngưỡng script ban đầu) sang **`L-NONE`** sau khi soi `cam01`/`cam07` xác nhận các `Cyclist` thấp là xe đạp đỗ và `Car` chỉ bị self-occlusion.

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Quy tắc `L-XY` dựa trên `points_in` nhạy với self-occlusion ở xe dài nên cần kết hợp `Cyclist` hoặc đo trực tiếp độ tăng điểm khi dịch thử `(dx, dy)` để chắc chắn hơn nữa.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (`E1–E8`) chỉ ảnh hưởng vài đối tượng rời rạc do nhiễu tự nhiên của model, không làm hỏng cả lô; còn lỗi cả lô (`L-*`) là sai lệch có tính hệ thống lặp trên toàn bộ một class hoặc cả lô, lệch rõ so với các lô khác và sửa được bằng 1 phép biến đổi chung. Ví dụ: `lo1` bị **`L-XY`** — chạy `python src/batch_checks.py data --out ket-qua/batch_report.json` cho thấy `Car` (`n=141`) lệch tâm `0,205 m` (`dx=−0,198, dy=+0,053`), `Cyclist` (`n=69`) lệch `0,284 m` (`dx=−0,174, dy=+0,225`) trong khi `Cyclist` ở 5 lô còn lại chỉ `0,005–0,079 m`, kèm `18` cờ `E6`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số mục tiêu cải thiện rõ về mức tham chiếu/lô sạch, cờ lỗi giảm, không gây lỗi mới cho class khác và xác minh thực tế trên box khác đạt yêu cầu; nếu xấu đi thì hoàn tác. Ví dụ ở `lo6` (`fix_log.csv` dòng 5, `dz = −0,45 m`): trung vị đáy `Car` về từ **`−1,23 m` → `−1,68 m`** (`b−gz: +0,518 → +0,068 m`), cờ `E2` giảm **`135 → 73`** (`batch_report_sau_sua.json` về `L-NONE`). Tôi xác minh bằng cách mở 2 box **khác** Vòng 2 (`s01f56:p11` Car và `s03f57:p22` Cyclist, ghi `pass=3, opened=Y` trong `audit_log.csv`), cả hai đều bám sát mặt đường (`+0,026 m`, `+0,082 m`) và hết cờ `E2`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **Hold** và giữ nguyên **Hold** đến lúc nộp (không được chọn Release khi mẫu dưới 8 box). Lệnh `qc_sample.py draw` sẽ lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60; nhóm xem đủ 7 box, ghi trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) kèm `"root_cause"` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong `ket-qua/diagnosis.json`, và ghi lý do cùng seed rút mẫu trong `ket-qua/decision.md`.
