# Báo cáo cá nhân · Day 25 · P5

- **Họ và tên:** Nguyễn Khánh Trình
- **MSSV:** 03026
- **Mã vai:** P5, thành viên thứ 5 (nhắc giờ, điều phối đổi vòng, kiểm tên tệp và rò rỉ dữ liệu, slide `present.pdf`, `group_report.md`)
- **Lô giữ trên máy:** lo6

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| T1 | Cùng P4 đo mốc trên frame Day 24 `s01f58`, viết `src/p5_t1_table.py` tự điền bảng 3 lệnh `cost` vào `prelabel_report.md` | `ket-qua/prelabel_report.md`, `src/p5_t1_table.py` |
| T4 vòng 1 | Đọc báo cáo script cho **lo6** (nghi mạnh `L-Z` toàn lô `+0,5 m`), chọn 3 box bàn giao P1 làm Vòng 2 | `ket-qua/batch_report.json` |
| T4 vòng 2 | Mở 3 box xác nhận **lo5** (`s05f19:p17`, `s01f18:p21`, `s01f40:p21`) trên máy P4 → xác nhận `L-NONE` (không sửa) | `ket-qua/audit_log.csv` (dòng 20–22) |
| T4 vòng 3 | Mở 2 box khác xác minh sau sửa **lo4** (`s02f06:p12`, `s03f52:p13`) trên máy P3 | `ket-qua/audit_log.csv` (dòng 18–19), `ket-qua/batch_report_sau_sua.json` |
| T5–T6 | Cùng P3 hoàn thiện phiếu lỗi `TK-3.md` (`L-SIZE` Car `lo4`); chấm 8 box QC của **lo6** (`0/8` lỗi chính/nặng); soát tệp trước `lock-d25` | `ket-qua/tickets/TK-3.md`, `ket-qua/qc.csv` |
| T7–T8 | Hoàn thiện 5 slide `ket-qua/present.pdf` (chỉ bảng, biểu đồ, sơ đồ) và `report/team/group_report.md` | `ket-qua/present.pdf`, `report/team/group_report.md` |

Ngân sách cuối buổi: **26/40 lượt** (`P5` mở **5** lượt: 3 ở `lo5`, 2 xác minh ở `lo4`).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | Sửa pre-label tiết kiệm `66,2%` công (`12,5` vs `37,0` công Day 24 v1) | Chạy `src/p5_t1_table.py --frame s01f58`: xử lý 10 box đầu tốn `1,8` công (sửa 3, xóa 1), giảm công còn lại vs Day 24 v1 từ `12,5 → 10,7`. | Rút bài học về ngưỡng tin cậy `pp_score ≥ 0,85` đưa lên Slide 5 |
| Vòng 1 · lo6 | Nghi **`L-Z`** cả lô: mọi class của `lo6` bị nâng khỏi mặt đất `~0,45–0,55 m` (`135` cờ `E2`, nhiều nhất 6 lô) | `batch_report.json`: `Car +0,518 m` (`n=128`), `Cyclist +0,555 m` (`n=59`), `Pedestrian +0,873 m` (`n=5`); các lô khác `Car` chỉ `+0,05–0,14 m`. `L-SIZE` Car (`53%`) và `L-XY` Car là cảnh báo nhầm giống các lô khác. | Bàn giao 3 box (`s04f47:p1`, `s02f34:p7`, `s01f43:p5`) cho P1 mở Side view & sửa `--dz` ở Vòng 2 |
| Vòng 2 · lo5 | Xác nhận **`lo5` = `L-NONE`** (giữ nguyên pre-label gốc, không tạo `lo5_fixed.json`) | Mở 3 box trên máy P4: `s05f19:p17` (`Car`, `867` pts, `base=−1,58 m` khớp đường, `E2` chỉ do lề đường kéo `ground_z=−2,07 m`), `s01f40:p21` (`Cyclist`, `476` pts, chuẩn), `s01f18:p21` (`Pedestrian` trên vỉa hè, lỗi `E3` lẻ `l=1,17 m`). | Chuyển sang QC độc lập ở T6, tránh sửa oan gây trừ điểm |
| Vòng 3 · lo4 | Xác nhận phép sửa **`lo4`** (`--class Car --scale-l/w/h 1.16 --keep-base`) đạt yêu cầu → giữ `lo4_fixed.json` | Mở 2 box khác Vòng 1: `s02f06:p12` (`lwh 3,35×1,62×1,17 → 3,89×1,88×1,35`, điểm trong box `216 → 660`) và `s03f52:p13` (`3,84×1,52×1,16 → 4,46×1,77×1,35`, điểm `251 → 1.282`), cả hai hết cờ `E3`, đáy giữ sát đất. | Ghi nhận vào `audit_log.csv` (dòng 18–19) và hoàn thiện phiếu `TK-3.md` |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-SIZE` (`53,1%` Bảng 4.3) và `L-XY` (`0,315 m`) trên `Car` ở `lo6` | `lo6` có `0` cờ `E3` trên `Car` và `Cyclist` lệch tâm chỉ `0,013 m` — chứng tỏ `lo6` chỉ bị lỗi duy nhất là `L-Z`, không bị `L-SIZE` hay `L-XY`. | Đã ghi nhận vào Slide 3 & `script_note.md` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4 s02f06:p12` (Car, `13,0 m`, `216` điểm LiDAR ở bản gốc) | Ban đầu nhìn sơ qua có hơn 200 điểm bên trong nên dễ tưởng đủ, nhưng kiểm tra kích thước (`3,35×1,62×1,17 m`) thấy bị co nhỏ mất cả phần đầu và nóc xe; sau khi scale `1,16×` giữ đáy, box ôm đủ `660` điểm LiDAR. | Xác nhận giữ bản sửa `lo4_fixed.json` |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): Giữ nguyên `lo5` là `L-NONE` (không đề xuất hạ `z` hay chỉnh `Pedestrian`) sau khi mở 3 box thấy cờ `E2` ở `s05f19:p17` chỉ do lề đường kéo thấp `ground_z`, còn `Pedestrian` chỉ là lỗi lẻ trên vỉa hè.

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Khi làm Slide 4 tổng hợp "điều nhóm bỏ sót", tôi thấy nhóm chưa mở trực tiếp box ở dải `30–50 m` trong T4 (chỉ phủ ở QC T6) — sẽ cập nhật thêm ngay sau khi nghe đáp án T7 từ Coach.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box (`E1–E8`) chỉ xảy ra lẻ tẻ trên vài vật thể (do che khuất, ở xa hoặc nhiễu cục bộ), không làm hỏng cả lô và chỉ cần ghi vào phiếu lỗi. Lỗi cả lô (`L-*`) là cùng một độ lệch lặp đồng loạt trên cả class hoặc toàn bộ lô, lệch rõ hơn hẳn các lô khác của cùng model và khắc phục được bằng một phép biến đổi chung. Ví dụ: `lo6` mắc **`L-Z`** — `ket-qua/batch_report.json` ghi `Car` (`n=128`) có trung vị đáy `−1,230 m` (lệch `+0,510 m` so với tham chiếu `−1,74 m`) và `median(base − ground_z) = +0,518 m`, `Cyclist` (`n=59`) `+0,555 m`, kèm `135` cờ `E2` (cao nhất 6 lô).

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số mục tiêu tiến gần tham chiếu và các lô sạch, số cờ lỗi giảm mạnh, không làm tệ đi class khác và các box mở kiểm chứng mới đều cải thiện rõ; ngược lại phải hoàn tác và bỏ bản sửa khỏi `ket-qua/`. Ví dụ ở `lo4` (`fix_log.csv` dòng 4, `--class Car --scale-l/w/h 1.16 --keep-base`): tỉ lệ `Car` trong Bảng 4.3 tăng từ **`0% → 53%`**, trung vị kích thước từ **`3,54×1,49×1,27 m` → `4,11×1,72×1,48 m`**, cờ `E3` giảm **`48 → 1`** (`batch_report_sau_sua.json` sạch cờ). Tôi xác minh bằng cách mở 2 box **khác** Vòng 1 (`s02f06:p12` và `s03f52:p13`, ghi `pass=3, opened=Y` trong `audit_log.csv`): số điểm trong box tăng gấp `3–5` lần và hết cờ `E3`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm bắt buộc chọn **Hold** và giữ **Hold** đến khi nộp. Lệnh `qc_sample.py draw` sẽ rút toàn bộ 7 box đủ điều kiện của lô đó và bù từ các lô khác cho đủ 60; nhóm chấm hết 7 box, ghi trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng `"root_cause"` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong `ket-qua/diagnosis.json`, và ghi lý do cùng `random.seed("XeBayTestna")` trong `ket-qua/decision.md`.
