# Báo cáo Sprint Script kiểm lỗi vòng 1 — Nhom42 (`CP05`)

Báo cáo đo năng lực phát hiện lỗi của bộ 8 luật thuần LiDAR/cuboid trong `ket-qua/checks.py` bằng `scripts/script_eval.py` trên toàn bộ **10 snapshot vòng 1** trước lượt kiểm (`r1_L1..L5_T.csv` cho `luot=2` của `K1`, và `r1_L1..L5_K1.csv` cho `luot=3` của `K2`), đối chiếu với **628 dòng** trong `ket-qua/audit_log_r1.csv`. Không sử dụng snapshot `_K2` để đo chỉ số phát hiện lỗi vòng 1.

## 1. Danh sách 8 luật kiểm lỗi và căn cứ thiết kế

| Luật | Hàm trong `checks.py` | Mã lỗi | Nhóm | Cơ chế & ngưỡng kiểm thuần LiDAR / cuboid | Căn cứ (`guideline_v0.md` & dữ liệu r1) |
| --- | --- | --- | --- | --- | --- |
| `R_DAY` | `rule_day` | `E2` | Starter | Lấy phân vị 5% z trong vành 4 m quanh hộp (`>=12` điểm quanh mặt đất), bắt `\|bottom - ground\| > 0,30 m`. | `R-NHOM42-04`: sai số đáy > 0,30 m ghi E2 chính. |
| `R_SIZE` | `rule_size` | `E3` | Starter | Kiểm tra `(l, w, h)` ngoài dải `SIZES * [0,85; 1,15]`. | Bộ khung kiểm tra gốc của starter. |
| `R_PTS` | `rule_pts` | `E6` | Starter | Bắt cuboid chứa `< 5` điểm LiDAR bên trong hộp. | `R-NHOM42-08`: rà hộp trống / thưa điểm. |
| `R_KHUAT` | `rule_khuat` | `E8` | Mới 1 | Chiếu tia góc phương vị từ gốc LiDAR: bắt hộp chưa bật `occluded` nhưng bị hộp gần hơn (`d_a < d_b - 0,8 m`, `top_a >= z_b - h_b/4`) che ≥ 30% góc nhìn. | `R-NHOM42-01` & 248 ca `E8` thực tế trên `_T`. |
| `R_HUONG` | `rule_huong` | `E1` | Mới 2 | Với `Car/Truck/Bus`, so `yaw` với các xe khác trong hành lang cùng làn (`\|du\| <= 28 m`, `\|dv\| <= 1,8 m`): bắt khi có `>= 2` xe ngược ≥ 150° và `0` xe cùng hướng (`<= 35°`). | `R-NHOM42-03` & 16 ca ngược đầu 180° trên `_K1`. |
| `R_TAM` | `rule_tam` | `E7` | Mới 3 | Bắt `BEV-IoU > 0,12` với hộp lân cận, hoặc tâm hình học cụm điểm (`(p2+p98)/2` trên nền +0,25 m) lệch ngang `\|mid_v\| > max(0,45 m; 0,30·w)` hoặc `sp_u >= 0,65·l` nhưng `\|mid_u\| > 0,45 m`. | `R-NHOM42-06` (`Tâm lệch rõ > 0,30 m`) tránh nhầm xe quét một mặt đuôi. |
| `R_KICHTHUOC_B43` | `rule_kichthuoc_b43` | `E3` | Mới 4 | Kiểm tra `(l, w, h)` theo ngưỡng chặt Bảng 4.3 (`Car l 3,4..5,3; w 1,6..2,15; h 1,35..2,1`; `Truck l >= 4,8`; `Bus l >= 9,5`; `Pedestrian <= 0,90`). | `R-NHOM42-06`: phát hiện hộp lọt lưới ±15% rộng của `R_SIZE`. |
| `R_MA_CANH_QUAN` | `rule_ma_canh_quan` | `E6` | Mới 5 | Bắt hộp `>= 5` điểm nhưng là hộp ma: sát thân xe ego (`d < 3,6 m, \|x\| < 1,5 m`), lơ lửng (`z > +0,45 m` hoặc `gap > 0,78 m`), dưới tán cây (`>= 24` điểm trên nóc `top+0,45..4,0 m`) hoặc bám dải bụi cây liên tục ngoài hai đầu (`ext_u >= 40`, đã loại vùng ego `< 3,5 m` khi không có hộp kề). | `R-NHOM42-08` & 194 ca `E6` thực tế có mật độ 50–2500 điểm. |

**Cách kiểm chứng luật (theo `RULES.md` mục 9):** tách riêng kiểm thử đơn vị tổng hợp bằng `local/test_checks_synthetic.py` (**8/8 ca tổng hợp đạt**, không trộn vào số đo dữ liệu thật) và đo thực nghiệm độc lập bằng `scripts/script_eval.py` trên dữ liệu VF thật. Sau khi kiểm BEV vòng đầu phát hiện vùng điểm nắp ca-pô ego `< 3,5 m` gây cờ nhầm cho `ext_u` (`s01f52 #6599`), đã sửa trực tiếp bộ lọc `non_ego` trong `checks.py` và chạy đo lại toàn bộ.

## 2. Số đo tổng hợp, theo mã lỗi và theo luật (`script_eval_r1.json`)

- **Phạm vi đo:** `10` snapshot (`r1_L1..L5_T.csv` và `r1_L1..L5_K1.csv`), `audit_so_duoc = 628`, `audit_ngoai_mau = {}`.
- **Tổng hợp toàn bộ vòng 1:** **`co = 959`**, **`khop = 379`**, **`recall = 379/628 = 0,604`**, **`precision_toi_thieu = 379/959 = 0,395`**.

### Bảng theo mã lỗi (`theo_ma_loi`)

| Mã lỗi | Audit (`mẫu số recall`) | Số cờ (`mẫu số precision`) | Khớp (`tử số`) | Recall (`khớp/audit`) | Precision tối thiểu (`khớp/cờ`) | Ghi chú kỹ thuật |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `E1` | 16 | 24 | 11 | **0,688** (`11/16`) | **0,458** (`11/24`) | 5 ca bỏ sót ở ngã tư/ít hơn 2 xe đối chứng cùng làn; các cờ dư xuất phát từ lỗi sẵn có trên `_T` chưa được K1 sửa hoặc bị hộp ma bụi cây trên `_K1` bỏ phiếu ngược. |
| `E2` | 2 | 260 | 2 | **1,000** (`2/2`) | **0,008** (`2/260`) | Luật starter `R_DAY` nhạy với vỉa hè/bồn cây nâng cao (`s01f52 #6610`) trong khi phần lớn lỗi `E2` đã được lượt `T` chỉnh trước `_T`. |
| `E3` | 96 | 86 | 22 | **0,229** (`22/96`) | **0,256** (`22/86`) | 74 ca `E3` không khớp là xe vẫn nằm trong Bảng 4.3 nhưng được `K1` nới/thu nhẹ 15–30% cho khít cụm điểm; `R_KICHTHUOC_B43` bắt thêm 14 ca vượt lưới `R_SIZE`. |
| `E4` | 2 | 0 | 0 | **0,000** (`0/2`) | **`null`** (`0/0`) | Mẫu số `precision` bằng `0` (`0` cờ): `checks.py` chỉ đọc đám mây điểm `.bin` nên không phân biệt hình thái thùng hàng/khoang khách giữa `Car` và `Truck`; giữ nguyên `null`. |
| `E6` | 194 | 204 | 66 | **0,340** (`66/194`) | **0,324** (`66/204`) | Kết hợp `R_PTS` (`4`) và `R_MA_CANH_QUAN` (`63`). Nhiều hộp ma thân cây/bụi cây ở dải phân cách nằm cùng độ cao vỉa hè cần ảnh camera để phân biệt. |
| `E7` | 70 | 124 | 30 | **0,429** (`30/70`) | **0,242** (`30/124`) | Sau tinh chỉnh `R_TAM`, độ chính xác tăng từ `0,034` lên `0,242` nhờ lọc bớt xe chỉ có mặt đuôi (`single-sided L-scan`). |
| `E8` | 248 | 261 | 248 | **1,000** (`248/248`) | **0,950** (`248/261`) | Luật bắt tốt nhất toàn sprint: khớp toàn bộ `248/248` ca ở `_T`, chỉ dư `13` ca trên `_K1` sau khi `K1` nới xe che phía trước. |
| `E5` | 0 | 0 | 0 | — | — | Không có dòng `E5` ở lượt 2–3 (`audit_ngoai_mau = {}`); phát hiện vật thiếu đòi hỏi ảnh camera (`2D`) nên không nằm trong phạm vi 8 luật LiDAR thuần. |

### Bảng theo từng luật (`theo_luat`)

| Luật | Mã lỗi | Số cờ (`mẫu số precision`) | Khớp (`tử số`) | Precision tối thiểu (`khớp/cờ`) | Đánh giá nhanh |
| --- | --- | ---: | ---: | ---: | --- |
| `R_KHUAT` | `E8` | 261 | 248 | **0,950** (`248/261`) | Bắt rất chuẩn xác; các cờ thừa là che khuất mới phát sinh hoặc mới nới ở `_K1`. |
| `R_SIZE` | `E3` | 8 | 8 | **1,000** (`8/8`) | Precision tuyệt đối cho kích thước cực đoan, nhưng độ phủ thấp (`8/96`). |
| `R_HUONG` | `E1` | 24 | 11 | **0,458** (`11/24`) | Tốt trên đường nhiều xe cùng làn; nhiễu khi trên `_K1` còn hộp ma bỏ phiếu ngược ở làn kế. |
| `R_MA_CANH_QUAN` | `E6` | 178 | 63 | **0,354** (`63/178`) | Phủ thêm 63 ca hộp ma giàu điểm (`>=5` điểm) mà `R_PTS` bỏ lọt; đã lọc ca ego giả `#6599`, lưu ý hộp ma tồn ở cả `_T` và `_K1` bị đếm 2 lần vào mẫu số cờ. |
| `R_KICHTHUOC_B43` | `E3` | 86 | 22 | **0,256** (`22/86`) | Bắt đủ các xe ngoài Bảng 4.3 (`#6604`, `#6621`, `#6624`), nhạy ở biên dưới (`1,59 m` vs `1,60 m`). |
| `R_TAM` | `E7` | 124 | 30 | **0,242** (`30/124`) | Cải thiện từ phiên bản đầu (`0,034 -> 0,242`), bắt tốt xe lệch ngang/lệch dọc toàn thân. |
| `R_PTS` | `E6` | 29 | 4 | **0,138** (`4/29`) | Cờ thừa chủ yếu là xe thật ở xa `> 25 m` chỉ dính 1–4 tia LiDAR. |
| `R_DAY` | `E2` | 260 | 2 | **0,008** (`2/260`) | Precision thấp nhất do lẫn bồn cây/vỉa hè nâng cao (`gap` giả). |

## 3. Đối chiếu trực quan cờ đúng và cờ chưa khớp cho đủ 8 luật (`bev_viz.py`)

Đã xuất ảnh BEV + Side bằng `scripts/bev_viz.py` từ `ket-qua/flags_eval_r1.csv` trên đúng snapshot đối chiếu (giữ PNG trong `local/cp5_bev_r1_T/`, `local/cp5_bev_r1_K1/`, `local/cp5_bev_r1_L2K1/`, `local/cp5_bev_r1_L3K1/`, `local/cp5_bev_r1_L5K1/`, không đưa vào `ket-qua/`).

| Luật | Ví dụ cờ đúng (`khop_audit=1`, tối đa 3 ca) | Ví dụ chưa khớp audit (`khop_audit=0`, tối đa 2 ca & kết luận từ BEV) |
| --- | --- | --- |
| `R_DAY` | `r1_L2_K1.csv s04f38 #6929 (E2)`, `r1_L3_K1.csv s04f46 #7101 (E2)` — hai xe bị lơ lửng trên mặt đường, được K2 hạ đáy. | `r1_L1_K1.csv s01f52 #6610` (`local/cp5_bev_r1_K1/s01f52_6610.png`): **cờ nhầm** vì làn xe đạp/vỉa hè nâng cao so với lòng đường `-1,26 m`; `s01f52 #6606`: bụi cây nâng cao trên lề. |
| `R_SIZE` | `r1_L1_T.csv s01f52 #6604 (E3)`, `s03f33 #6680 (E3)`, `s03f33 #6702 (E3)` — `Pedestrian` dài 1,20 m và `Bus` mới 3,89 m. | Không có (`UNM = []`, precision `8/8 = 1,000`). |
| `R_PTS` | `r1_L1_K1.csv s05f19 #6744 (0 điểm)`, `r1_L2_K1.csv s05f24 #6966 (3 điểm)`, `r1_L3_K1.csv s02f18 #7026 (1 điểm)` — đều là hộp ma `E6`. | `r1_L1_K1.csv s05f19 #6752 (1 điểm)`, `r1_L2_K1.csv s01f10 #6791 (1 điểm)`: **cờ nhầm** — qua camera đối chiếu đây là xe thật ở xa `24–29 m` chỉ dính 1 tia LiDAR. |
| `R_KHUAT` | `r1_L1_T.csv s01f01 #6568`, `#6569`, `#6570` (`E8`) — bị che `100%` sau `#6573(Car)`. | `r1_L1_K1.csv s01f01 #6576` (`local/cp5_bev_r1_K1/s01f01_6576.png`): **lỗi thật còn sót** do xe tải `#7468` phía trước sau khi K1 nới kích thước đã che mất xe con `#6576`; `r1_L1_K1.csv s05f19 #7479`. |
| `R_HUONG` | `r1_L1_K1.csv s01f52 #6601` (`local/cp5_bev_r1_K1/s01f52_6601.png`), `#6603`, `r1_L2_K1.csv s01f10 #6778` (`local/cp5_bev_r1_L2K1/s01f10_6778.png`) — đều quay 86–88° ngược với đoàn xe 266–268°. | `r1_L5_K1.csv s05f56 #7437`: **cờ nhầm do nhiễu K1** — 2 hộp ma bụi cây chưa xóa (`#7432`, `#7436`) nằm trong hành lang `\|dv\| <= 1,8 m` bỏ phiếu ngược chiều `273°`. |
| `R_TAM` | `r1_L1_T.csv s01f01 #6580`, `s01f52 #6592` (`local/cp5_bev_r1_T/s01f52_6592.png`), `#6594` — cụm điểm dồn lệch rõ trong BEV, được K1 dịch tâm 0,49–0,67 m. | `r1_L1_K1.csv s01f01 #6579` (`local/cp5_bev_r1_K1/s01f01_6579.png`) và `#7469`: **cờ nhầm L-scan** — xe thật chỉ quét 1 mặt hông nên `mid_v` lệch về mặt có điểm. |
| `R_KICHTHUOC_B43` | `r1_L1_T.csv s01f52 #6604`, `#6621 (Truck 4,00 m)`, `#6624` (`E3`). | `r1_L1_K1.csv s01f01 #6579 (w=1,59 m)`, `#6584`: **cờ nhạy biên** quanh ngưỡng dưới Bảng 4.3 (`1,59 m` vs `1,60 m`). |
| `R_MA_CANH_QUAN` | `r1_L1_K1.csv s01f52 #6607`, `s02f46 #6634`, `#6636` (`z=+0,58 m`); `r1_L3_K1.csv s01f24 #6987` (`local/cp5_bev_r1_L3K1/s01f24_6987.png`) — đều là hộp ma cây/trên cao. | `r1_L1_K1.csv s01f52 #6610` (`local/cp5_bev_r1_K1/s01f52_6610.png`): **cờ nhầm** do bụi cây chạy dọc sát bên cạnh xe đạp nâng cao trên vỉa hè; `r1_L1_K1.csv s03f33 #6673`. (Ca ego giả `#6599` ở bản đầu đã được xử lý sạch.) |

## 4. Kết quả kiểm thử ca tự tạo (tách riêng) và chạy thử cổng QC vòng 2 (`L1`–`L5`)

- **Kiểm thử ca tự tạo (`local/test_checks_synthetic.py`):** tách riêng khỏi mọi số đo dữ liệu thật, kiểm dương và kiểm âm trên đám mây điểm tổng hợp cho đủ 8 luật (kể cả ca xe chạy sát phía trước ego `x=6,0 m` và đa giác trùng khít `IoU=1,0`): **8/8 ca đạt** (`ALL 8 SYNTHETIC UNIT TESTS PASSED CLEANLY!`).
- **Chạy thử `ket-qua/checks.py` làm cổng QC trên mốc sau vòng 1 (`r1_L1..L5_K2.csv`, `536` hộp trong `50 m`):**
  - `L1`: `36 / 123` | `L2`: `33 / 100` | `L3`: `24 / 102` | `L4`: `38 / 102` | `L5`: `32 / 109` (tổng **`163` cờ trên `536` hộp**, giảm rất sâu so với `959` cờ ở bản nháp `_T`/`_K1`), sẵn sàng làm cổng kiểm soát ở `CP07` sau khi thông qua đề xuất CR ở `CP06` (ví dụ điều chỉnh `R_DAY` cho vỉa hè nâng cao và rà thêm biên dưới kích thước Bảng 4.3).
