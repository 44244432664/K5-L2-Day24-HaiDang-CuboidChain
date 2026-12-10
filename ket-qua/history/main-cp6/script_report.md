# Báo cáo Script — Luật kiểm lỗi cuboid vòng 1 (Nhom42 · Day 24)

**Người viết:** Đặng Minh Quân (2A202603171) · **Chặng:** CP05 · **Vòng:** 1
**Đầu vào:** snapshot `ket-qua/snapshots/r1_L<n>_T.csv` và `r1_L<n>_K1.csv` (bản người kiểm thực sự xem). Không chấm điểm `r1_L<n>_K2.csv`, vì lỗi ở đó đã được sửa nên recall gần bằng 0 theo cấu trúc.
**Dữ liệu:** `E:\tailieu\vin_AI\Data-VF` (5 sequence, 60 frame LiDAR mỗi sequence, 7 camera). Phạm vi: tâm vật trong `sqrt(x²+y²) ≤ 50 m`.
**Môi trường:** Python 3.10.6, numpy 1.26.4. Số liệu lấy từ `scripts/script_eval.py`; danh sách cờ thô nằm ở `flags_eval_r1.csv`.

## 1. Bộ luật

`ket-qua/checks.py` có 7 luật. Ba luật đầu là luật mẫu; bốn luật còn lại thêm theo lỗi audit vòng 1.

| Luật | Mã lỗi | Kiểm tra gì | Ngưỡng / điều kiện |
| --- | --- | --- | --- |
| `R_DAY` | E2 (đáy) | Đáy hộp so với mặt đường ước lượng từ điểm bên cạnh hộp | Khoảng hở đáy > 0.30 m |
| `R_SIZE` | E3 (kích thước) | Từng chiều so với dải tham chiếu của lớp | Bất kỳ chiều l / w / h nào ngoài `SIZES` × 0.85–1.15 |
| `R_PTS` | E6 (hộp ma) | Số điểm LiDAR trong hộp | Ít hơn 5 điểm |
| `R_CENTER` | E7 (tâm) | Tâm cụm điểm LiDAR so với tâm hộp | Lệch tâm theo phương ngang > 0.85 m; tối thiểu 10 điểm |
| `R_OVERLAP` | E8 (che khuất) | Hộp bên cạnh chia sẻ phần lớn footprint của hộp này | Hàng xóm trong 5.0 m, khoảng cách tâm < 3.5 m, chia sẻ > 30% điểm footprint của chính hộp |
| `R_AXIS` | E1 (hướng) | Trục dài hộp so với độ dài kéo dài của cụm điểm (sai trục ~90°) | `l > w + 0.30`, độ trải theo phương ngang > 1.15× độ trải theo trục dọc; tối thiểu 15 điểm |
| `R_CLASS_SHAPE` | E4 (lớp) | Kích thước bất hợp lý so với lớp đã gán | Car `l > 5.4`; Bus `w < 2.4` hoặc `h < 2.9`; Truck `w > 2.7` hoặc `h > 3.0`; Pedestrian `h > 2.05` hoặc `w > 0.95`; Cyclist `h < 1.25` hoặc `h > 2.1` |

## 2. Số liệu tổng (vòng 1)

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | --- | --- | --- |
| Recall | 74 hộp khớp với lỗi audit | 431 dòng audit so được | **0.172** |
| Precision (giới hạn dưới) | 74 cờ khớp | 965 cờ duy nhất `(frame, box, code)` | **0.077** |

Precision là **giới hạn dưới**: một cờ không có dòng audit có thể là lỗi người kiểm cũng bỏ sót. Cờ đó phải được mở bằng BEV trước khi kết luận là cờ nhầm.

- Dòng audit trong mẫu: 431 · Dòng audit ngoài mẫu (E5 / ID lạ): 0.
- Snapshot đã chạy: `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`, `r1_L4_T`, `r1_L4_K1`, `r1_L5_T`, `r1_L5_K1`.

## 3. Kết quả theo mã lỗi

| Mã | Audit (mẫu số) | Cờ | Khớp | Recall | Precision (giới hạn dưới) |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 hướng | 16 | 57 | 2 | 2/16 = **0.125** | 2/57 = **0.035** |
| E2 đáy | 0 | 260 | 0 | **null** (không có dòng audit để so) | 0/260 = **0.000** |
| E3 kích thước | 95 | 8 | 8 | 8/95 = **0.084** | 8/8 = **1.000** |
| E4 lớp | 2 | 2 | 0 | 0/2 = **0.000** | 0/2 = **0.000** |
| E6 hộp ma | 0 | 29 | 0 | **null** (không có dòng audit để so) | 0/29 = **0.000** |
| E7 tâm | 70 | 592 | 62 | 62/70 = **0.886** | 62/592 = **0.105** |
| E8 che khuất | 248 | 17 | 2 | 2/248 = **0.008** | 2/17 = **0.118** |

Recall để `null` vì vòng 1 không có mẫu số cho mã đó; **null** không có nghĩa là recall bằng 0.

## 4. Kết quả theo luật

| Luật | Mã | Cờ | Khớp | Precision (giới hạn dưới) |
| --- | --- | ---: | ---: | ---: |
| `R_SIZE` | E3 | 8 | 8 | 8/8 = **1.000** |
| `R_CENTER` | E7 | 592 | 62 | 62/592 = **0.105** |
| `R_OVERLAP` | E8 | 17 | 2 | 2/17 = **0.118** |
| `R_AXIS` | E1 | 57 | 2 | 2/57 = **0.035** |
| `R_CLASS_SHAPE` | E4 | 2 | 0 | 0/2 = **0.000** |
| `R_DAY` | E2 | 260 | 0 | 0/260 = **0.000** |
| `R_PTS` | E6 | 29 | 0 | 0/29 = **0.000** |

## 5. Ca khớp đúng (cờ = lỗi audit)

| Snapshot | Frame | Hộp | Lớp | l × w × h (m) | Luật / mã | Vì sao khớp |
| --- | --- | --- | --- | --- | --- | --- |
| `r1_L1_T` | s01f52 | #6604 | Pedestrian | 1.20 × 0.82 × 1.56 | `R_SIZE` / E3 | Chiều dài và chiều rộng nằm ngoài dải tham chiếu Pedestrian |
| `r1_L1_T` | s03f33 | #6680 | Pedestrian | 2.00 × 0.71 × 1.74 | `R_SIZE` / E3 | Chiều dài quá lớn cho một người đi bộ |
| `r1_L1_T` | s01f01 | #6572 | Car | 4.79 × 1.88 × 1.55 | `R_CENTER` / E7 | Tâm cụm điểm lệch rõ so với tâm hộp |
| `r1_L1_K1` | s04f23 | #7473 | Car | 3.40 × 1.68 × 1.35 | `R_AXIS` / E1 | Độ kéo dài của cụm điểm không khớp trục dài hộp |
| `r1_L4_K1` | s03f11 | #7202 | Car | 4.28 × 1.75 × 1.57 | `R_AXIS` / E1 | Độ kéo dài của cụm điểm không khớp trục dài hộp |
| `r1_L2_T` | s03f48 | #6887 | Cyclist | 1.88 × 0.77 × 1.75 | `R_OVERLAP` / E8 | Chia sẻ footprint với hàng xóm gần, phù hợp với che khuất |
| `r1_L3_T` | s03f59 | #7065 | Cyclist | 1.84 × 0.74 × 1.71 | `R_OVERLAP` / E8 | Chia sẻ footprint với hàng xóm gần, phù hợp với che khuất |

## 6. Ca chưa khớp (chưa chắc là cờ nhầm)

Các ca này có `khop_audit = 0`. Theo quy trình lab, mỗi ca đã được mở bằng BEV trước khi kết luận; ảnh BEV giữ ở `local/bev_r1_K1/` và không thuộc hồ sơ nộp công khai.

| Snapshot | Frame | Hộp | Lớp | l × w × h (m) | Luật / mã | Đọc bằng BEV |
| --- | --- | --- | --- | --- | --- | --- |
| `r1_L1_K1` | s01f52 | #6606 | Cyclist | 1.84 × 0.80 × 1.84 | `R_DAY` / E2 | Ước lượng mặt đường cho thấy đáy vượt khoảng hở; audit không ghi E2 |
| `r1_L1_K1` | s05f19 | #6744 | Car | 3.97 × 1.72 × 1.48 | `R_PTS` / E6 | Ít hơn 5 điểm trong hộp; audit không ghi E6 |
| `r1_L1_K1` | s05f19 | #7479 | Truck | 4.80 × 2.56 × 3.13 | `R_CLASS_SHAPE` / E4 | Chiều cao và rộng ở biên Truck; audit không ghi E4 |
| `r1_L1_K1` | s01f01 | #7469 | Pedestrian | 0.56 × 0.76 × 1.74 | `R_OVERLAP` / E8 | Kề cạnh một hộp khác; audit không ghi E8 |
| `r1_L1_K1` | s01f01 | #6583 | Car | 4.05 × 1.77 × 1.49 | `R_AXIS` / E1 | Trải trục ở biên; BEV cho thấy hướng có thể chấp nhận được, vẫn cần kiểm camera |

**Ghi chú so khớp:** trên snapshot K1, dòng audit so được chỉ là các lượt kiểm thứ hai (E1, E4). Cờ sinh ra ở đó cho E2 / E6 / E7 / E8 không có dòng audit lượt hai để khớp, nên việc không khớp **không phải** bằng chứng của cờ nhầm; precision các mã này là giới hạn dưới.

### Ca tự tạo (tách khỏi số đo dữ liệu thật)

`R_CLASS_SHAPE` không có ca khớp audit trong dữ liệu vòng 1, nên luật được kiểm trên một hộp tự tạo, giữ ngoài số đo recall/precision:

- `Car` tự tạo với `l = 7.0 m` → luật trả về `E4` (chiều dài ngoài dải Car, có thể đổi nhãn Truck/Bus).
- `Car` bình thường với `l = 4.5 m` → luật không gắn cờ.

Ca tự tạo này không được tính trong `flags_eval_r1.csv` hay `script_eval_r1.json`.

## 7. Giới hạn (luật chỉ dùng hình học không bắt được gì)

1. **E1 đảo đầu 180°.** Footprint cuboid đối xứng, nên mây điểm không phân biệt được đầu và đuôi. Cả 16 ca E1 audit đều là đảo 180°; `R_AXIS` chỉ lọc được ca sai trục ~90°. Vẫn cần camera hoặc hướng của vật cùng làn để xác nhận một ca đảo đầu.
2. **E8 che khuất.** Che khuất vòng 1 được đánh giá từ góc nhìn camera. Trong BEV nhiều vật che được tham chiếu nằm xa hộp, nên luật gần chồng chỉ bắt được nhóm ca kề cận; đây là lý do recall E8 thấp.
3. **E3 nắn trong dải.** `R_SIZE` chỉ bắt hộp ngoài dải tham chiếu. Các chỉnh kích thước nhỏ nằm trong dải không dò được từ hình học.
4. **E4 đổi lớp.** Chọn đúng lớp cần bằng chứng camera; luật hình dạng chỉ gắn cờ lệch kích thước cực đoan.
5. **E2 / E6.** Vòng 1 không ghi dòng audit cho các mã này, nên recall là `null`. Chúng vẫn chạy như bộ lọc cho vòng 2.

## 8. Tái tạo

```powershell
# Xuất cờ trên một snapshot (ví dụ: snapshot tác giả L1)
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "E:\tailieu\vin_AI\Data-VF" --out ket-qua/flags.csv

# Recall / precision so với audit vòng 1, trên snapshot T và K1
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv `
  --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv `
  --data-vf "E:\tailieu\vin_AI\Data-VF" --round 1 `
  --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json

# Tùy chọn: kiểm BEV các cờ chưa khớp (giữ local)
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_K1.csv `
  --data-vf "E:\tailieu\vin_AI\Data-VF" --checks ket-qua/checks.py --out local/bev_r1_K1
```

Số liệu đọc bằng máy: `ket-qua/script_eval_r1.json`. Danh sách cờ kèm trạng thái khớp: `ket-qua/flags_eval_r1.csv`.
