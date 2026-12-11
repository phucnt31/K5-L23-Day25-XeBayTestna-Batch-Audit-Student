# Báo cáo cá nhân · Day 25 · P1

- **Họ và tên:** Nguyễn Thiên Phúc
- **MSSV:** 03339
- **Mã vai:** P1 (Lead bài lab · phụ trách hướng dẫn, kế hoạch `audit_plan.md`, luật quyết định, `diagnosis.json`, máy chung & quản lý 3 mốc Git)
- **Lô giữ trên máy:** lo1, lo2 *(máy chung giữ đủ `data/` 6 lô)*

## Phần việc

| Chặng | Việc tôi làm | Tệp bằng chứng |
|---|---|---|
| Chuẩn bị & T2 | Điền `TEAM.md`, giải nén 6 lô trên máy chung, lập & push `audit_plan.md` trước 15:00 | `TEAM.md`, `ket-qua/audit_plan.md` |
| T1 | Tạo `local/t1_s01f58_cvat.zip`, xuất `local/t1_pre.csv`, hỗ trợ P4 chốt `prelabel_report.md` | `ket-qua/prelabel_report.md` |
| T3 | Review ngưỡng `batch_rule_*` cùng P2, kiểm mốc `script` | `src/batch_checks.py`, `ket-qua/batch_report.json` |
| T4 vòng 1 | Đọc báo cáo script và phân tích số liệu cho **lo1, lo2** | `ket-qua/batch_report.json`, bảng dưới (bàn giao danh sách box cho vòng 2) |
| T4 vòng 2 | Mở box và sửa **lo6** (ngồi máy P5) | `ket-qua/audit_log.csv` (pass=2), `ket-qua/fix_log.csv`, `ket-qua/lo6_fixed.json` |
| T4 vòng 3 | Xác minh sau sửa **lo5** (ngồi máy P4), gom `lo*_fixed.json` chạy `batch_report_sau_sua.json` | `ket-qua/audit_log.csv` (pass=3), `ket-qua/batch_report_sau_sua.json` |
| T6–T8 | Chấm QC `lo1, lo2`, đồng chốt `decision.md`, `diagnosis.json`, khóa `lock-d25` và nộp `submit-d25` | `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json` |

Ngân sách cuối buổi: <số>/40 lượt (P1 mở <số> lượt).

## Phiếu cá nhân

<!-- Điền trong lúc làm, TRƯỚC khi coach công bố đáp án ở T7. -->

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu (`s01f58`) | *(Điền kết luận cuối sau khi hoàn tất bản sửa trên CVAT)* | `pre-label → Day 24 v1`: giữ 17, sửa 18, xóa 5, thêm 2, công sửa 12,5 (tiết kiệm 66,2% so với vẽ mới 37) | Hoàn tất sửa 10 box đầu trên CVAT, đo 2 lệnh `cost` còn lại và `checks.py` Day 24 |
| Vòng 1 · lo1 | Rất mạnh nghi **`L-XY`** (lệch vị trí mặt bằng đồng loạt trên cả 3 class: box lệch khoảng `(+0,40; −0,40) m` so với cụm điểm LiDAR, cần dịch ngược `dx ≈ −0,40 m, dy ≈ +0,40 m`) | • **Theo `ket-qua/batch_report.json` (`batch_rule_xy`):** `Car` (`n=141`, 123 box đủ điểm) lệch `dx = −0,198 m, dy = +0,053 m` (`offset = 0,205 m > 0,20 m`); `Cyclist` (`n=69`, 64 box đủ điểm) lệch `dx = −0,174 m, dy = +0,225 m` (`offset = 0,284 m > 0,20 m`).<br>• **Kiểm tra bổ sung dịch đồng loạt `(dx = −0,40 m, dy = +0,40 m)` trên đủ 100% box trong 50 m (`data/lo1/lidar/*.bin`):** tổng điểm LiDAR lọt trong box tăng mạnh trên **mọi class**: `Car` (`n=141`) tăng **+42,1%** (`24.158 → 34.330`, tối ưu ở `−0,40; +0,30` là `+44,8%`), `Cyclist` (`n=69`) tăng **+71,1%** (`4.819 → 8.246`), `Pedestrian` (`n=9`) tăng **+251,7%** (`143 → 503`).<br>• **Theo `ket-qua/flags.csv`:** `lo1` có **18 cờ `E6`** (< 5 điểm trong box, cao nhất 6 lô) và **90 cờ `E2`** (41%), trong khi kích thước `Car` (`4,038 × 1,728 × 1,488 m`, chỉ `1` cờ `E3`) bình thường. | **Bàn giao Vòng 2 (`P2`) mở tối đa 3 box `lo1` trên máy P1 (soi Top view / BEV):**<br>1. `s01f29:p11` (`pp_id=518`, Car, 9,4 m, 343 điểm, cờ `E2`)<br>2. `s01f29:p27` (`pp_id=900`, Car, 18,7 m, 62 điểm, cờ `E2`)<br>3. `s01f29:p37` (`pp_id=339`, Cyclist, 8,7 m, 434 điểm, cờ `E2`)<br>Xác nhận chiều lệch trên Top view rồi chạy `fix_lot.py` (dự kiến `--dx -0.4 --dy 0.4` cho toàn lô). |
| Vòng 1 · lo2 | Tạm nhận định **`L-NONE`** (nhãn rất chuẩn ở `Car`, `Truck`, `Pedestrian`), nhưng cần mở CVAT kiểm chứng 2 điểm chưa đủ bằng chứng từ script: hướng `yaw` trên camera và các box `Cyclist` thấp chiều cao (`h = 0,92–1,17 m`) | • **Theo `ket-qua/batch_report.json`:** `Car` (`n=61`) `4,386 × 1,827 × 1,559 m` (sát chuẩn VF `4,42 × 1,80 × 1,55 m`), đáy `−1,753 m` (tham chiếu `−1,74 m`), `b−gz = +0,079 m`; `Truck` (`n=8`) & `Pedestrian` (`n=13`) đạt **100%** trong Bảng 4.3, đáy chuẩn. Kiểm tra dịch lưới trên đủ 61 `Car` chỉ đổi `+0,3%` (`28.458 → 28.557`), chứng tỏ cờ `L-XY` ở `lo2` là do LiDAR chỉ phản xạ mặt gần xe (self-occlusion), không phải lệch cả lô.<br>• **Theo `ket-qua/flags.csv`:** toàn lô chỉ có `1` cờ `E6` và `15/114` cờ `E2` (13%, thấp nhất 6 lô), `pp_score` để trống (bình thường).<br>• **Điểm cần soi:** `8/10` cờ `E3` rơi vào `Cyclist` (`n=30`, trung vị `h = 1,476 m`, có 6 box `h = 0,92–1,17 m`), `Bus` chỉ có `n=2` trong 50 m (`s05f28:p9` dài `6,35 m`), và chỉ có `0/3` cặp `Cyclist–Car ≤ 8 m` nên script không đủ cặp để kiểm `L-YAW`. | **Bàn giao Vòng 2 (`P2`) mở tối đa 3 box `lo2` trên máy P1 (xem cả ảnh camera + side view):**<br>1. `s01f05:p3` (`pp_id=3`, Cyclist, 22,4 m, `2,45×0,78×1,15`, cờ `E2/E3`) — xem camera xác định là xe máy/xe đạp đỗ không người hay lỗi `L-SIZE` + kiểm hướng.<br>2. `s05f28:p4` (`pp_id=4`, Car, 9,2 m, 1.380 điểm) — kiểm ảnh camera xác nhận đầu xe đúng hướng (loại trừ `L-YAW`).<br>3. `s03f33:p6` (`pp_id=6`, Cyclist, 23,5 m, `2,30×0,81×1,13`, cờ `E3`) hoặc 1 box `Truck` (`s03f33:p3`, `pp_id=3`) để kiểm tra chéo thêm class. |
| Vòng 2 · lo6 | | | |
| Vòng 3 · lo5 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | Cảnh báo `L-Z` của script starter trên `lo1` (hoặc số lượng `90` cờ `E2` ở `lo1`) không phải lỗi độ cao gốc mà là hệ quả phụ của lỗi dịch ngang `L-XY` (box lệch khỏi thân xe/vùng mặt đất đúng); ngoài ra cờ `E3` trên `Bus` ở `lo2` (`n=2`) là mẫu quá nhỏ không đủ kết luận lỗi cả lô | Ở `lo1`, đáy trung vị `Car` là `−1,63 m` (`b−gz = +0,068 m`, sát đất), chỉ vì box dịch ngang `~0,4 m` nên nhiều box bị tính `ground_z` lệch và dính `18` cờ `E6`. Ở `lo2`, chỉ có 2 box `Bus` trong 50 m. | Sửa `L-XY` ở `lo1` trước rồi đo lại `E2`/`L-Z` sau sửa; bỏ qua gắn cờ cả lô cho class `n < 5` như `Bus` ở `lo2` |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một quyết định tôi đã đổi sau khi mở box (đưa vào slide 4): <…>

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: <…>

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

*(Điền hoàn chỉnh sau khi chốt số liệu `batch_report.json` của nhóm.)*

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

*(Điền số liệu trước/sau từ `fix_log.csv` + `batch_report_sau_sua.json` và 2 box xác minh ở Vòng 3.)*

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Nhóm chọn **Hold** và giữ **Hold** đến lúc nộp. Lệnh `qc_sample.py draw` sẽ lấy toàn bộ 7 box đủ điều kiện của lô đó và bù từ các lô khác cho đủ 60; nhóm chấm hết 7 box, ghi thêm trường `"qc_shortfall"` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) cùng `"root_cause"` hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong `ket-qua/diagnosis.json`, và ghi lý do cùng seed rút mẫu trong `ket-qua/decision.md`.
