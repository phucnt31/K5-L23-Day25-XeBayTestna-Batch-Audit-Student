# Pre-label có tiết kiệm công không · Nhóm XeBayTestna

Frame Day 24 đã đo: s01f58 · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost <A.csv> <B.csv> --frame s01f58`

Trạng thái: hàng 2 đã đo (P1, `local/t1_pre.csv` so với `local/day24_v1.csv`). Hàng 1 và 3 chờ P4/P5 sửa xong 10 box đầu trên CVAT và xuất `local/t1_final.csv`; khi có tệp, chạy `python src/p5_t1_table.py --frame s01f58` để điền tự động.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | | | | | |
| pre-label → Day 24 v1 | 17 | 18 | 5 | 2 | 12,5 |
| bản bạn sửa → Day 24 v1 | | | | | |

Vẽ mới toàn bộ tốn 1 × số box. Sửa pre-label tiết kiệm được: so với nhãn Day 24 v1 (37 box), vẽ mới tốn 37 công còn sửa pre-label tốn 12,5 công, tiết kiệm 24,5 công (66,2%). Pre-label có 40 box: 17 dùng được ngay (42,5%), 18 phải chỉnh, 5 box thừa phải xóa và model bỏ sót 2 vật.

Một lỗi `checks.py` bắt được: Chưa đo (chạy `checks.py` Day 24 trên `local/t1_pre.csv` với `--data-vf` trỏ dữ liệu Day 24) · Một lỗi nó bỏ sót: Chưa đo

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f58 | Chưa chọn | | | Chọn trong 17 box "giữ nguyên" khi sửa trên CVAT |
| s01f58 | Chưa chọn | | | |
| s01f58 | Chưa chọn | | | |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f58 | Chưa chọn | | | Chọn trong 5 box phải xóa hoặc 18 box phải sửa |
| s01f58 | Chưa chọn | | | |
| s01f58 | Chưa chọn | | | |

Tôi tin model ở <class / khoảng cách / tình huống> vì <bằng chứng>: chưa kết luận, chờ bảng 3 box tin/không tin.
