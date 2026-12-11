# Báo cáo cá nhân · Day 25 · P3

- **Họ và tên:** Hoàng Hải Đăng
- **MSSV:** 03189
- **Mã vai:** P3, phụ trách nhật ký (`audit_log.csv`, `fix_log.csv`), ngân sách 40 lượt, báo cáo lỗi model và phiếu lỗi
- **Lô giữ trên máy:** lo4

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Đối chiếu kết quả đo mốc trên frame Day 24 `s01f58` để so sánh với điểm yếu Day 24 ở T5 | `ket-qua/prelabel_report.md`, `ket-qua/model_defect_report.md` |
| T4 vòng 1 | Đọc báo cáo script và mở xác nhận 3 box `Car` cho **lo4** (`L-SIZE`, ghi dòng `thay đổi 11:37` trong `audit_plan.md`) | `ket-qua/batch_report.json`, `ket-qua/audit_log.csv` (dòng 2–4) |
| T4 vòng 2 | Mở 3 box soi camera & sửa **lo3** (`L-YAW` Cyclist, `dyaw = 3,1416`) trên máy P2 | `ket-qua/audit_log.csv` (dòng 13–15), `ket-qua/fix_log.csv`, `ket-qua/lo3_fixed.json` |
| T4 vòng 3 | Mở 2 box khác xác minh sau sửa **lo1** (`s01f59:p10`, `s01f59:p32`) trên máy P1; đối chiếu **lo2** sạch | `ket-qua/audit_log.csv` (dòng 8–9), `ket-qua/batch_report_sau_sua.json` |
| Cả buổi | Tổng hợp `audit_log.csv` & `fix_log.csv`, giữ chặt ngân sách 26/40 lượt | `ket-qua/audit_log.csv`, `ket-qua/fix_log.csv` |
| T5–T6 | Viết `model_defect_report.md` và phiếu lỗi `TK-1`, `TK-2`, `TK-4` (cùng P5 viết `TK-3`); chấm 10 box QC của **lo4** (`0/10` lỗi chính/nặng) | `ket-qua/model_defect_report.md`, `ket-qua/tickets/TK-*.md`, `ket-qua/qc.csv` |
| Công cụ | Viết `src/p3_report.py`: bảng class × khoảng cách × lô, đối chiếu ngân sách với kế hoạch, nháp phiếu lỗi | `src/p3_report.py` |

Ngân sách cuối buổi: **26/40 lượt** (`P3` mở **8** lượt: 3 ở `lo4`, 3 ở `lo3`, 2 xác minh ở `lo1`).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | Pre-label tiết kiệm `66,2%` công (`12,5` vs `37,0` công), nhưng vẫn lặp 2 điểm yếu Day 24 (`E2` ở xa & box thừa/ngược hướng) | `15/18` box sửa và `4/5` box xóa trên `s01f58` bị cờ `E2`; `p18` (`0,473`) là box ma ngay trên ego, `p34` (`0,287`) vượt qua `checks.py`. | Đưa 2 điểm yếu Day 24 này vào Mục 4 `model_defect_report.md` |
| Vòng 1 · lo4 | Xác nhận **`L-SIZE`** trên `Car` (3/3 box mở CVAT: `pp_id 156, 419, 883` điểm LiDAR tràn ra ngoài box; hệ số co `≈ 0,86`) | `Car` `lo4` trung vị `3,54 × 1,49 × 1,27 m`, `0%` trong Bảng 4.3 (`n = 135`), `48` cờ `E3` (các lô khác `0–1`). `Cyclist` đáy `−1,14 m` giống `lo1` (`−1,18 m`) do làn xe đạp cao, không phải `L-Z`. | Trừ 3 lượt này vào suất Vòng 2 của `lo4` (đã ghi `thay đổi 11:37`), bàn giao P4 sửa thẳng `--scale 1.16 --keep-base` |
| Vòng 2 · lo3 | Xác nhận **`L-YAW`** trên toàn bộ `38` box `Cyclist` → đã sửa `--class Cyclist --dyaw 3.1416` (`lo3_fixed.json`) | Soi 3/3 box trên `cam08` (`s03f45:p2`, `p34`) và `cam06` (`s04f59:p9`): cả 3 xe đạp/xe máy đều đi sang trái nhưng box chỉ sang phải ngược `180°`, trong khi `Car` đúng hướng. Sau xoay, cặp ngược hướng giảm `7/17 (41,2%) → 3/17 (17,6%)`. | Bàn giao P4 mở 2 box khác (`s04f59:p14`, `s03f14:p17`) xác minh ở Vòng 3 |
| Vòng 3 · lo1, lo2 | Xác nhận phép sửa **`lo1`** (`dx=−0,35, dy=+0,35`) tốt vượt trội; giữ **`lo2` = `L-NONE`** | Mở 2 box khác Vòng 2 ở `lo1`: `s01f59:p10` (`Car`, điểm trong box tăng `343 → 851`, `b−gz=+0,061 m`) và `s01f59:p32` (`Cyclist`, `138 → 358`). `batch_report_sau_sua.json` sạch cờ cả `lo1` và `lo2`. | Ghi nhận vào `audit_log.csv` & `fix_log.csv`, chuyển sang T5 |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` của script ban đầu ở `lo3` (`Pedestrian`, `n=7`) là nhầm | Cờ bật chỉ vì `Pedestrian` `lo3` có đáy `−1,73 m` so với tham chiếu `−1,46 m`, nhưng so với mặt đất quanh box chỉ lệch `+0,005 m`; `Car` và `Cyclist` sát đất (`+0,049 / +0,065 m`). | Đã cùng P1/P2 cập nhật rule yêu cầu `n ≥ 15` và đồng thuận cả `REF_BASE` lẫn `ctx.ground_z` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo3 s04f59:p9` (Cyclist, `pp_id=49`, `15,4 m`, `137` điểm, 0 cờ `E2/E3/E6`) | Không dính bất kỳ cờ box nào trong `flags.csv`, kích thước `1,95×0,67×1,73 m` và đáy `b−gz=+0,085 m` rất đẹp, nhưng mở `cam06` thấy mũi tên box quay ngược `180°` so với người đạp xe. | Xác nhận `L-YAW` và xoay toàn bộ 38 box `Cyclist` của `lo3` |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): Không vội tin cảnh báo `L-YAW` `41,2%` sát ngưỡng ở `lo3` cho đến khi soi `cam08`/`cam06` xác nhận 3/3 `Cyclist` ngược `180°`; đồng thời bác bỏ cờ `L-Z` nhầm trên `Pedestrian` `lo3` và `Cyclist` `lo4`.

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Bảng `class × khoảng cách × lô` cho thấy tỉ lệ cờ ở dải `30–50 m` cao đều ở mọi lô — cần kiểm thêm ở T7 xem có mẫu lỗi đặc biệt nào ở cự ly xa không.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (`E1–E8`) chỉ nằm ở vài box rời rạc, model nào cũng có, nên ghi vào phiếu lỗi và lô vẫn có thể Release. Lỗi cả lô là cùng một độ lệch lặp trên gần như mọi box của một class trong một lô và lệch rõ so với các lô khác của cùng model, nên chỉ cần một phép biến đổi chung là sửa được cả lô. Ví dụ ở nhóm tôi: lô **`lo4`** bị **`L-SIZE`** trên **`Car`** (`n=135`): trung vị kích thước là `3,540 × 1,486 × 1,274 m`, `0,0%` nằm trong Bảng 4.3 và `48` cờ `E3` (`35,6%`), trong khi các lô khác đạt `~4,03 × 1,73 × 1,50 m` và chỉ `0–1` cờ `E3` (`ket-qua/batch_report.json`). Ai chạy lại `python src/batch_checks.py data --out ket-qua/batch_report.json` cũng ra cùng số này.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Tôi giữ phép sửa khi chỉ số của lô về gần các lô khác và gần mức tham chiếu, không làm xấu đi class khác và xác minh trên box mới đạt tốt hơn; nếu chỉ số tệ hơn thì hoàn tác. Với **`lo1`** (`fix_log.csv` dòng 2, `dx=−0,35, dy=+0,35`): độ lệch tâm `Cyclist` giảm từ **`0,284 m` → `0,024 m`**, `Car` từ **`0,205 m` → `0,109 m`**, cờ `E6` giảm **`18 → 5`** (`ket-qua/batch_report_sau_sua.json` về `L-NONE`). Để xác minh, tôi mở 2 box **không** dùng để đo tham số (`s01f59:p10` Car và `s01f59:p32` Cyclist, ghi `pass=3, opened=Y` trong `audit_log.csv`), thấy điểm LiDAR trong box tăng mạnh (`343 → 851` và `138 → 358`).

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **Hold** và giữ Hold đến lúc nộp. Lệnh rút mẫu `qc_sample.py draw` lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60. Nhóm xem hết, rồi ghi `qc_shortfall` cho lô này trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) vì Hold bắt buộc có nguyên nhân gốc. Lý do và seed rút mẫu ghi trong `ket-qua/decision.md`.
