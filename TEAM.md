# TEAM · Day 25

- Mã nhóm: XeBayTestna
- Lớp: K5-L23

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03339 | Nguyễn Thiên Phúc | P1 | Lead bài lab, phụ trách hướng dẫn, kế hoạch (`audit_plan.md`), luật quyết định, `diagnosis.json`, máy chung & quản lý Git (giữ task `lo1`, `lo2`) |
| 03220 | Trịnh Vinh Khánh | P2 | Phụ trách script (`src/batch_checks.py`, `fix_lot.py`), `batch_report.json`, `script_note.md` (giữ task `lo3`) |
| 03189 | Hoàng Hải Đăng | P3 | Phụ trách nhật ký (`audit_log.csv`, `fix_log.csv`), kiểm soát ngân sách 40 lượt, `model_defect_report.md`, phiếu lỗi `TK-*` (giữ task `lo4`) |
| 03250 | Trần Ngọc Quân | P4 | Phụ trách T1 (`prelabel_report.md`), QC ≥ 60 box (`qc.csv`), đồng chốt `decision.md` (giữ task `lo5`) |
| 03026 | Nguyễn Khánh Trình | P5 | Nhắc giờ, điều phối đổi vòng, kiểm tên tệp & rò rỉ dữ liệu, làm `present.pdf` (5 slide) và `group_report.md` (giữ task `lo6`) |

## Chia vòng

**Nhóm 5 người (đang áp dụng)**

| Vòng | P1 (Phúc) | P2 (Khánh) | P3 (Đăng) | P4 (Quân) | P5 (Trình) |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Nguyễn Thiên Phúc (Lead · máy chung · giữ `lo1`, `lo2`) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Trịnh Vinh Khánh (giữ `lo3`) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Hoàng Hải Đăng (giữ `lo4`) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Trần Ngọc Quân (giữ `lo5`) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Nguyễn Khánh Trình (giữ `lo6`) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
