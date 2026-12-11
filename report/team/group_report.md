# Báo cáo nhóm · Day 25

- **Mã nhóm:** XeBayTestna · **Level/lớp:** K5-L23
- **Phân công:** [TEAM.md](../../TEAM.md) (`P1` Nguyễn Thiên Phúc — Lead, `P2` Trịnh Vinh Khánh, `P3` Hoàng Hải Đăng, `P4` Trần Ngọc Quân, `P5` Nguyễn Khánh Trình; chia 3 vòng T4)
- **Bằng chứng:** [thư mục bài nộp](../../ket-qua/) · Slide trình bày: [present.pdf](../../ket-qua/present.pdf)

## T1 · Pre-label có tiết kiệm công không

Frame Day 24 `s01f58` (`40` box pre-label vs `37` box chuẩn `Day 24 v1`): sửa pre-label tốn **12,5** đơn vị công so với **37,0** đơn vị công nếu vẽ mới từ đầu (tiết kiệm **24,5** đơn vị công = **66,2%**). Khi xử lý 10 box đầu (`p1`–`p10`: giữ 6, sửa 3 là `p6/p8/p9`, xóa 1 box ma `p10`), công sửa thực hiện là **1,8** và công còn lại so với Day 24 v1 giảm từ `12,5 → 10,7`. Chi tiết: [prelabel_report.md](../../ket-qua/prelabel_report.md).

## Bảng 6 lô

| Lô | Chẩn đoán ban đầu (mã `L-*`, số đo) | Phép sửa giữ lại (`fix_log.csv`) | QC (box xem / lỗi) | Quyết định | Nguyên nhân gốc |
|---|---|---|---|---|---|
| lo1 | **`L-XY`** toàn lô (`Car` lệch `0,205 m`, `Cyclist 0,284 m`, `18` cờ `E6`) | `dx=−0,35; dy=+0,35` (`220` box → `lo1_fixed.json`; `Cyc 0,024 m`, `E6=5`) | `12` box · `2` chính, `0` nặng (16,7%, max `E2 1/12`) | **Release** | `quy trình` |
| lo2 | **`L-NONE`** (`Car 4,39×1,83×1,56 m`, đáy `−1,75 m`, `Truck`/`Ped` 100% Bảng 4.3; chỉ lỗi lẻ `E1`/xe đạp đỗ) | Giữ nguyên pre-label gốc | `9` box · `0` chính, `0` nặng (0,0%) | **Release** | — *(lỗi lẻ model)* |
| lo3 | **`L-YAW`** `Cyclist` (`7/17 = 41,2%` ngược hướng, `cam08`/`cam06` xác nhận `3/3` ngược `180°`) | `--class Cyclist --dyaw 3.1416` (`38` box → `lo3_fixed.json`; ngược hướng `17,6%`) | `9` box · `0` chính, `0` nặng (0,0%) | **Release** | `model` |
| lo4 | **`L-SIZE`** `Car` (`3,54×1,49×1,27 m`, `0%` Bảng 4.3, `48` cờ `E3`) | `--class Car --scale-l/w/h 1.16 --keep-base` (`135` box → `lo4_fixed.json`; `4,11×1,72×1,48 m`, `E3=1`) | `10` box · `0` chính, `0` nặng (0,0%) | **Release** | `quy trình` |
| lo5 | **`L-NONE`** (`Car` 69% Bảng 4.3 `0` `E3`, `Cyclist` 94% Bảng 4.3, ngược hướng `13%`) | Giữ nguyên pre-label gốc | `12` box · `3` chính (`E6` lẻ), `0` nặng (25,0%) | **Release** | — *(lỗi lẻ model)* |
| lo6 | **`L-Z`** toàn lô (`Car +0,518 m`, `Cyclist +0,555 m`, `135` cờ `E2`) | `--dz -0.45` (`192` box → `lo6_fixed.json`; `Car +0,068 m`, `E2=73`) | `8` box · `0` chính, `0` nặng (0,0%) | **Release** | `cảm biến` |

Ngân sách soi: **26/40 lượt** (`lo1: 5/7`, `lo2: 3/7`, `lo3: 5/7`, `lo4: 5/6`, `lo5: 3/6`, `lo6: 5/7`; dư `14` lượt, không lô nào vượt kế hoạch — [audit_log.csv](../../ket-qua/audit_log.csv)). QC độc lập: **60 box** (`≥ 8` box/lô trong bán kính `50 m`), seed `random.seed("XeBayTestna")` ([qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json)). Báo cáo lỗi model & 4 phiếu lỗi: [model_defect_report.md](../../ket-qua/model_defect_report.md), [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md), [TK-4](../../ket-qua/tickets/TK-4.md).

## Script cảnh báo đúng và nhầm

- **Đúng:** [src/batch_checks.py](../../src/batch_checks.py) phát hiện chính xác **4/4 lô có lỗi hàng loạt** (`lo1: L-XY`, `lo3: L-YAW`, `lo4: L-SIZE`, `lo6: L-Z`) trong [batch_report.json](../../ket-qua/batch_report.json) và xác nhận **0/6 lô còn cờ** trong [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (tổng cờ box giảm `516 → 394`).
- **Nhầm (ở bộ ngưỡng ban đầu trước tinh chỉnh 13:45):** `L-SIZE` báo nhầm cả 5 lô sạch do ngưỡng `valid_rate < 0,75` quá gắt với PointPillars (`Car` tự nhiên đạt `51%–69%`); `L-XY` báo nhầm `lo2`/`lo6` chỉ trên `Car` do self-occlusion bề mặt gần xe; `L-Z` báo nhầm trên `Pedestrian` ít mẫu (`lo3 n=7`, `lo5 n=10`) và làn xe đạp cao (`lo1`, `lo4`). Nhóm đã hiệu chỉnh ngưỡng và ghi nhận ở Mục 5 `audit_plan.md` ([script_note.md](../../ket-qua/script_note.md)).

## Kết luận sau phản biện và điều nhóm bỏ sót

- **Giữ / đổi quyết định:** Giữ nguyên **Release** cho cả 6/6 lô vì toàn bộ 4 lỗi cả lô đều đã được sửa trong dung sai (số liệu đối chiếu trước/sau rõ ràng trong `fix_log.csv`), `batch_report_sau_sua.json` sạch cờ (`L-NONE` cả 6 lô) và mẫu QC 60 box có tỉ lệ lặp lỗi chính đều `≤ 25%` (`0` lỗi nặng). *(Nếu sau phản biện T8 nhóm quyết định đổi phán quyết lô nào, bổ sung `ket-qua/verdict_revised.json` kèm `root_cause` và cập nhật dòng này.)*
- **Điều nhóm bỏ sót (cập nhật sau T7):** Trong T4, nhóm ưu tiên mở dải `8–28 m` nên chưa mở trực tiếp box ở dải xa `30–50 m`, chưa mở `Truck`/`Bus` ở `lo2` (`n=8/2`) và `Pedestrian` ở 5 lô còn lại (`lo1/2/3/4/6`); ban đầu ở `lo1` cũng từng nghi nhầm `90` cờ `E2` là `L-Z` trước khi nhận ra đó là hệ quả của `L-XY`. *(Đối chiếu thêm ngay sau khi Coach công bố đáp án ở T7.)*
- **Bài học về việc tin kết quả model:** Pre-label tiết kiệm công lớn (`66,2%` ở T1) nhưng chỉ đáng tin khi kết hợp kiểm định 3 lớp: (1) đo toàn lô bằng script và **so chéo giữa các lô**, (2) mở soi có mục tiêu bằng LiDAR + Side view + Camera để tránh báo oan lô sạch, và (3) xác minh trên box khác sau khi sửa trước khi QC độc lập để chốt Release.
