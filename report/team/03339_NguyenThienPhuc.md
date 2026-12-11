# Báo cáo cá nhân · Day 25 · P1

- **Họ và tên:** Nguyễn Thiên Phúc
- **MSSV:** 03339
- **Mã vai:** P1 (Lead bài lab · phụ trách hướng dẫn, kế hoạch `audit_plan.md`, luật quyết định, `diagnosis.json`, máy chung & quản lý 3 mốc Git)
- **Lô giữ trên máy:** lo1, lo2 *(máy chung giữ đủ `data/` 6 lô)*

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| Chuẩn bị & T2 | Điền `TEAM.md`, giải nén 6 lô trên máy chung, lập & push `audit_plan.md` trước 15:00 | `TEAM.md`, `ket-qua/audit_plan.md` |
| T1 | Tạo `local/t1_s01f58_cvat.zip`, xuất `local/t1_pre.csv` & `local/t1_final.csv`, phối hợp P4/P5 chốt `prelabel_report.md` | `ket-qua/prelabel_report.md` |
| T3 | Review & tinh chỉnh ngưỡng `batch_rule_*` cùng P2, ghi `thay đổi 13:45` trong `audit_plan.md`, kiểm mốc `script` | `src/batch_checks.py`, `ket-qua/batch_report.json` |
| T4 vòng 1 | Đọc báo cáo script và phân tích số liệu cho **lo1, lo2** | `ket-qua/batch_report.json`, bảng dưới |
| T4 vòng 2 | Mở 3 box xác nhận và sửa **lo6** (`L-Z`, `dz = −0,45 m`) trên máy P5 | `ket-qua/audit_log.csv` (dòng 23–25), `ket-qua/fix_log.csv`, `ket-qua/lo6_fixed.json` |
| T4 vòng 3 | Đọc đối chiếu xác minh **lo5** (`L-NONE`, không sửa) và gom 4 file `lo*_fixed.json` chạy `batch_report_sau_sua.json` | `ket-qua/batch_report_sau_sua.json` |
| T6–T8 | Chấm QC `lo1, lo2` (21/60 box), đồng chốt `decision.md`, `diagnosis.json`, khóa `lock-d25` và nộp `submit-d25` | `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json` |

Ngân sách cuối buổi: **26/40 lượt** (`P1` mở **3** lượt ở Vòng 2 `lo6`).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | Pre-label tiết kiệm **66,2%** công so với vẽ từ đầu (`12,5` vs `37,0` công) | Xử lý 10 box đầu (`p1`–`p10`): giữ 6 (`p1`–`p5`, `p7`), sửa 3 (`p6/p8/p9`), xóa 1 box ma `p10` (`b−gz = −0,87 m`) → tốn `1,8` công; còn `10,7` công so với Day 24 v1. `Car < 20 m` có `score ≥ 0,85` rất tin cậy. | Không tin box có `pp_score < 0,45` (`p18`, `p34`, `p36`) |
| Vòng 1 · lo1 | Xác định nghi mạnh **`L-XY`** toàn lô (`dx ≈ −0,35, dy ≈ +0,35 m`) | `batch_report.json`: `Car` lệch `0,205 m` (`n=141`), `Cyclist` lệch `0,284 m` (`n=69`), `18` cờ `E6` (cao nhất 6 lô). Thử dịch đồng loạt làm điểm LiDAR trong box tăng mạnh trên cả 3 class (`Car +42%`, `Cyclist +71%`, `Ped +252%`). | Bàn giao 3 box (`s01f29:p11, p27, p37`) cho P2 mở Top view & sửa ở Vòng 2 |
| Vòng 1 · lo2 | Nhận định **`L-NONE`** (nhãn rất chuẩn, chỉ cần soi camera loại trừ `L-YAW` & kiểm `Cyclist` thấp) | `Car` `4,39×1,83×1,56 m`, đáy `−1,75 m` (`b−gz=+0,079 m`), `Truck`/`Ped` 100% Bảng 4.3, chỉ `1` cờ `E6` và `15` cờ `E2`. Có `8` cờ `E3` ở `Cyclist` (`h=0,92–1,17 m`) và chỉ `0/3` cặp `Cyclist–Car ≤ 8 m`. | Bàn giao 3 box cho P2 kiểm camera (`cam01/07`) ở Vòng 2 |
| Vòng 2 · lo6 | Xác nhận **`L-Z`** toàn lô (`192` box) → đã sửa `dz = −0,45 m` (`lo6_fixed.json`) | Mở 3/3 box (`s04f47:p1` `b−gz=+0,926 m`, `s02f34:p7` `+0,518 m`, `s01f43:p5` `+0,359 m`): Side view đều thấy đáy box lơ lửng rõ rệt trên mặt đường. Sau `dz=−0,45 m`: `Car` về `−1,68 m` (`b−gz=+0,068 m`), `Cyclist +0,105 m`, cờ `E2` giảm `135 → 73`. | Bàn giao P2 mở 2 box khác (`s01f56:p11`, `s03f57:p22`) xác minh ở Vòng 3 |
| Vòng 3 · lo5 | Xác nhận giữ nguyên **`lo5` = `L-NONE`** → **Release** | P5 đã mở kiểm chứng 3 box (`s05f19:p17`, `s01f18:p21`, `s01f40:p21`), không có lỗi lặp cả lô; `batch_report_sau_sua.json` sạch cờ; QC 12 box chỉ có 3 `E6` lẻ (`25% ≤ 30%`, 0 lỗi nặng). | Giữ nguyên bản gốc (`final_file = ""`), không sửa oan |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` (`90` cờ `E2`) ở `lo1` và `L-XY` trên `Car` ở `lo2` (`0,465 m`) | Ở `lo1`, `Car` đã sát mặt đất (`b−gz=+0,084 m`), các cờ `E2` là hệ quả của `L-XY` và làn xe đạp cao. Ở `lo2`, `Car` lệch tâm LiDAR một mặt (self-occlusion), còn `Cyclist` chỉ lệch `0,079 m`. | Đã hiệu chỉnh `src/batch_checks.py` (ghi `thay đổi 13:45` trong `audit_plan.md`) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s01f58:p6` (T1, Car, `pp_score = 0,877`, cự ly `6,6 m`) | Ban đầu thấy điểm tin cậy cao `0,877` và `1.426` điểm LiDAR nên định giữ nguyên, nhưng xoay Side view thấy đáy box lơ lửng `+0,25 m` và lệch tâm `0,28 m` so với Day 24 v1. | Đã hạ đáy `−0,25 m` và chỉnh cạnh trong `local/t1_final.csv` |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): Bỏ nghi ngờ `L-Z` ở `lo1` (chỉ sửa `L-XY` `dx = −0,35, dy = +0,35`), và điều chỉnh mức hạ độ cao `lo6` từ ước lượng ban đầu `−0,50 m` về `−0,45 m` để `Car` bám sát mặt đường (`b−gz = +0,068 m`, khớp các lô sạch).

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Ở dải xa `30–50 m` nhóm chưa mở trực tiếp ở T4 (chỉ phủ qua mẫu QC 60 box), nên sau T7 cần đối chiếu kỹ xem có lỗi lẻ nào ở dải xa bị bỏ sót không.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (`E1–E8`) chỉ xảy ra rời rạc trên vài vật thể do giới hạn tự nhiên của model (như 1 xe ngược hướng `E1` ở `lo2 s01f44:p29`), nên chỉ ghi vào phiếu lỗi và lô vẫn có thể Release. Lỗi cả lô (`L-*`) là cùng một độ lệch lặp đồng loạt trên cả một class hoặc toàn lô, lệch rõ rệt so với các lô còn lại và sửa được bằng một phép biến đổi chung. Ví dụ: `lo6` mắc **`L-Z`** — chạy `python src/batch_checks.py data --out ket-qua/batch_report.json` cho thấy `Car` (`n=128`) có trung vị đáy `−1,230 m` (lệch `+0,510 m` so với tham chiếu `−1,74 m`) và `median(base − ground_z) = +0,518 m` (trong khi `lo2/lo3/lo5` chỉ `+0,049` đến `+0,143 m`), kèm `135` cờ `E2`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số mục tiêu tiến sát giá trị tham chiếu và mặt bằng các lô sạch, tổng cờ lỗi giảm, không làm hỏng class khác, và các box xác minh mới đều tốt hơn; nếu chỉ số tệ hơn thì hoàn tác và xóa bản thử khỏi `ket-qua/`. Ví dụ ở `lo6` (`fix_log.csv` dòng 5, `dz = −0,45 m` cho 192 box): trung vị `base − ground_z` của `Car` giảm từ **`+0,518 m` → `+0,068 m`**, `Cyclist` từ **`+0,555 m` → `+0,105 m`**, tổng cờ `E2` giảm **`135 → 73`** (`batch_report_sau_sua.json` hết cờ `L-Z`). Xác minh bằng cách mở 2 box **khác** 3 box Vòng 2 (`s01f56:p11` `b−gz: +0,476 → +0,026 m`; `s03f57:p22` `+0,532 → +0,082 m`, ghi `pass=3, opened=Y` trong `audit_log.csv`).

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm bắt buộc chọn **Hold** và giữ nguyên **Hold** đến lúc nộp. Lệnh `qc_sample.py draw` sẽ rút toàn bộ 7 box đủ điều kiện của lô đó và bù từ các lô khác cho đủ 60; nhóm chấm hết cả 7 box, ghi thêm trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng `"root_cause"` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong `ket-qua/diagnosis.json`, và ghi lý do cùng `random.seed("XeBayTestna")` trong `ket-qua/decision.md`.
