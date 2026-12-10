# Báo cáo cải thiện sau vòng 2 (v1) · Nhóm Nhom42

Nguồn kiểm chứng: `ket-qua/audit_log_r2.csv` (`74` dòng kiểm chéo gồm `58` dòng lượt 2 và `16` dòng lượt 3; nguồn `PL=55`, `T=17`, `K1=2`; mức `chinh=66`, `nhe=8`; `co_bi_script_co: co=62, khong=12`), `ket-qua/audit_report_r2.json`, `ket-qua/script_eval_r2.json`, `ket-qua/member_report_v0.md` và bộ snapshot `r2_L1..L5_T/K1/K2.csv` (`532` cuboid cuối vòng 2: `Car=404, Cyclist=81, Pedestrian=22, Truck=17, Bus=8`). Báo cáo giữ nguyên định nghĩa, đơn vị và cơ sở so sánh đã chốt trước vòng 2 tại `member_report_v0.md`; **không xếp hạng người kiểm**.

> [!NOTE]
> **Trạng thái đề xuất đổi quy tắc (`ket-qua/cr_form.csv`):** Bốn đề xuất `ĐX-01`..`ĐX-04` vẫn đang ở trạng thái `cho_duyet` do chưa có xác nhận `da_duyet` từ Coach. Do đó vòng 2 giữ nguyên tiêu chí quy tắc `v0` ghi trong dự thảo `ket-qua/guideline_v1.md`, kết hợp cổng QC tự động `ket-qua/checks.py` trước mỗi lần bàn giao giữa các lượt `T -> K1 -> K2`.

---

## 1. So sánh hiệu quả vai tác giả (`T`) trước/sau và tỷ lệ đạt mục tiêu

Cùng định nghĩa và đơn vị đã chốt tại `member_report_v0.md`:
- **Chỉ số so sánh:** mật độ lỗi nguồn tác giả (`nguon_loi = T` trong `audit_report_r1.json` và `audit_report_r2.json`) trên `10` hộp tại snapshot `_T` của chính phần việc `L<n>` mà thành viên giữ cố định qua cả hai vòng.
- **Công thức mục tiêu (`RUBRIC.md`):** $\text{Tỷ lệ đạt} = \text{clamp}_{[0,\,1]}\!\left(\dfrac{\text{vòng 2} - \text{vòng 1}}{\text{mục tiêu} - \text{vòng 1}}\right)$. Giá trị trong bảng làm tròn 3 chữ số thập phân; phép tính tỷ lệ dùng số thực chính xác trước khi làm tròn (và đồng nhất ở mức 3 chữ số với số bảng cho điểm nhóm).

| Thành viên (vai `T`) | Phần | Hộp `_T` (`V1 -> V2`) | Lỗi `T` (`V1 -> V2`, chi tiết `V2`) | Mật độ `V1` (`lỗi/10 hộp`) | Mật độ `V2` (`lỗi/10 hộp`) | Mục tiêu `V2` | Tỷ lệ đạt `[0..1]` |
| --- | :---: | :---: | --- | ---: | ---: | ---: | ---: |
| `2A202603050` — Cao Quang Linh | `L1` | `163 -> 124` | `23 -> 7` (`5 E7, 2 E8`) | `1,411` (`23/163`) | `0,565` (`7/124`) | `<= 0,300` | **`0,762`** |
| `2A202603166` — Đặng Quốc Thái | `L2` | `157 -> 101` | `11 -> 3` (`1 E2, 2 E7`) | `0,701` (`11/157`) | `0,297` (`3/101`) | `<= 0,200` | **`0,806`** |
| `2A202603171` — Đặng Minh Quân | `L3` | `140 -> 103` | `9 -> 5` (`1 E2, 4 E7`) | `0,643` (`9/140`) | `0,485` (`5/103`) | `<= 0,200` | **`0,355`** |
| `2A202603190` — Nguyễn Hải Đăng | `L4` | `128 -> 98` | `14 -> 0` (không có) | `1,094` (`14/128`) | `0,000` (`0/98`) | `<= 0,250` | **`1,000`** |
| `2A202603199` — Nguyễn Tuấn Hưng | `L5` | `143 -> 106` | `17 -> 2` (`1 E7, 1 E8`) | `1,189` (`17/143`) | `0,189` (`2/106`) | `<= 0,250` | **`1,000`** |
| **Toàn nhóm (`L1`–`L5`)** | — | **`731 -> 532`** | **`74 -> 17`** (`12 E7, 3 E8, 2 E2`) | **`1,012`** (`74/731`) | **`0,320`** (`17/532`) | — | **TB: `0,785`** |

- **Điểm cải thiện dự kiến theo `RUBRIC.md`:** $7 \times \dfrac{0{,}7619 + 0{,}8062 + 0{,}3555 + 1{,}0000 + 1{,}0000}{5} = 7 \times 0{,}7847 = \mathbf{5{,}49 / 7{,}00}$ điểm.
- Toàn bộ lỗi `E1` (`3 -> 0`), `E3` (`28 -> 0`) và `E6` (`32 -> 0`) thuộc nguồn `T` trong vòng 1 đều biến mất ở lượt `T` vòng 2 nhờ bắt đầu từ tập `v0` đã sạch và áp dụng cổng `checks.py` ngay trước khi lưu `r2_L*_T.csv`; phần dư ở `T` vòng 2 chủ yếu tập trung vào lệch tâm `E7` (`12/17` lỗi `T`, chiếm `70,6%`), chạm đáy cục bộ `E2` (`2/17`) và phần che khuất cục bộ `E8` (`3/17`).

---

## 2. Ảnh hưởng của việc đổi người kiểm (`K1`/`K2`) ở vòng 2

Theo `ket-qua/schedule_r2.csv`, tác giả `T` và 6 frame của từng phần việc được giữ nguyên, chỉ **đổi chỗ hai vai `K1` và `K2`** giữa vòng 1 và vòng 2:
- `L1`: Vòng 1 (`K1=2A202603166`, `K2=2A202603171`) -> Vòng 2 (`K1=2A202603171`, `K2=2A202603166`)
- `L2`: Vòng 1 (`K1=2A202603171`, `K2=2A202603190`) -> Vòng 2 (`K1=2A202603190`, `K2=2A202603171`)
- `L3`: Vòng 1 (`K1=2A202603190`, `K2=2A202603199`) -> Vòng 2 (`K1=2A202603199`, `K2=2A202603190`)
- `L4`: Vòng 1 (`K1=2A202603199`, `K2=2A202603050`) -> Vòng 2 (`K1=2A202603050`, `K2=2A202603199`)
- `L5`: Vòng 1 (`K1=2A202603050`, `K2=2A202603166`) -> Vòng 2 (`K1=2A202603166`, `K2=2A202603050`)

Bảng dưới đối chiếu số lỗi `PL+T` tồn sau `K1` (bị `K2` bắt ở lượt 3 theo `audit_report_r1.json` và `audit_report_r2.json`) cùng số ca `nguon_loi = K1` ở hai vòng:

| Thành viên (vai `K1`) | Phần kiểm (`V1 -> V2`) | Hộp `_K1` (`V1 -> V2`) | Lượt 2 `K1` bắt ở `V2` | Tồn `PL+T` sau `K1` (`V1 -> V2`) | Ca `nguon_loi=K1` (`V1 -> V2`) | Mật độ tồn sau `K1` (`lỗi/10 hộp`) |
| --- | :---: | :---: | --- | --- | :---: | --- |
| `2A202603050` — Cao Quang Linh | `L5 -> L4` | `143 -> 98` | `10` (`8 E2, 2 E3`) | `31 -> 1` (`1 E7`) | `5 -> 0` | `2,168 -> 0,102` |
| `2A202603166` — Đặng Quốc Thái | `L1 -> L5` | `163 -> 106` | `9` (`5 E2, 2 E3, 1 E7, 1 E8`) | `38 -> 4` (`3 E7, 1 E3`) | `6 -> 1` (`E7`) | `2,331 -> 0,377` |
| `2A202603171` — Đặng Minh Quân | `L2 -> L1` | `157 -> 124` | `10` (`5 E7, 2 E8, 2 E2, 1 E3`) | `47 -> 3` (`3 E7`) | `14 -> 1` (`E7`) | `2,994 -> 0,242` |
| `2A202603190` — Nguyễn Hải Đăng | `L3 -> L2` | `140 -> 101` | `20` (`8 E2, 5 E3, 5 E8, 2 E7`) | `39 -> 1` (`1 E7`) | `5 -> 0` | `2,786 -> 0,099` |
| `2A202603199` — Nguyễn Tuấn Hưng | `L4 -> L3` | `128 -> 103` | `9` (`4 E7, 3 E2, 2 E3`) | `27 -> 5` (`5 E7`) | `3 -> 0` | `2,109 -> 0,485` |
| **Tổng lượt `K1`** | — | **`731 -> 532`** | **`58`** | **`182 -> 14`** | **`33 -> 2`** | **`2,490 -> 0,263`** |

**Giải thích cơ chế tác động của việc hoán đổi `K1`/`K2`:**
1. **Phá bỏ quán tính đọc trên cùng một lát dữ liệu:** Ở vòng 1, `K1` quen vị trí xe/cây của phần việc `L<n>` nên bỏ lọt `182` lỗi `PL+T` (`2,490/10` hộp) và tạo thêm `33` ca `nguon_loi = K1`. Khi sang vòng 2, người từng kiểm sâu `L<n>` ở vai `K2` (vốn đã quen nhận diện khung cảnh từ vòng 1 nhưng đổi thứ tự quét trước `T -> K1`) trở thành `K1` ở phần việc đó, giúp dứt điểm toàn bộ `58` ca `E2` (`26`), `E3` (`12`), `E7` (`12`), `E8` (`8`) ngay từ lượt 2.
2. **Đổi góc soi hình học của `K2` mới:** Người giữ vai `K1` ở vòng 1 khi chuyển sang `K2` ở vòng 2 nhìn lại đúng phần việc mình đã kiểm nhưng trên bản mới kèm cổng `checks.py`, qua đó tập trung vào các lệch tâm tinh vi ở mép biên mà lượt 2 bỏ qua: `15/16` lỗi `K2` bắt ở lượt 3 là `E7` (`13 PL + 2 K1`), cùng `1` ca `E3` (`PL`), kéo số ca `E1`, `E2`, `E4`, `E6`, `E8` tồn sau `K1` về **`0`**.
3. **Giảm lỗi phát sinh từ chính bước sửa (`nguon_loi = K1`):** Nhờ quy trình chạy `checks.py` ngay sau khi sửa và kiểm tra BEV + 7 camera trước bàn giao, số lỗi do `K1` chỉnh chưa tới điểm giảm từ `33` xuống còn `2` (`#6579` ở `s01f01` `L1` và `#7414` ở `s05f07` `L5`, đều là `E7` căn tâm theo cụm LiDAR hai đầu).

---

## 3. Hiệu năng cổng QC (`checks.py`) ở vòng 2 và giải thích các cờ còn lại ở bản `v1`

- **Số cờ theo lượt bàn giao (`checks.py`, phạm vi `<= 50 m`):**
  - Vào vòng 2 (`r1_L*_K2`): **`163`** cờ (`L1: 36, L2: 33, L3: 24, L4: 38, L5: 32`) trên `536` hộp trong `50 m`.
  - Sau `T` (`r2_L*_T`): **`143`** cờ (`L1: 27, L2: 37, L3: 19, L4: 33, L5: 27`) trên `531` hộp trong `50 m`.
  - Sau `K1` (`r2_L*_K1`): **`92`** cờ (`L1: 20, L2: 15, L3: 15, L4: 23, L5: 19`).
  - Sau `K2` (`r2_L*_K2`, tập `v1` chốt nghiệm thu): **`81`** cờ (`L1: 19, L2: 14, L3: 12, L4: 22, L5: 14`, giảm **`50,3%`** so với đầu vào vòng 2).
- **Đối chiếu `scripts/script_eval.py` vòng 2 (`script_eval_r2.json` trên `r2_*_T` & `r2_*_K1`):**
  - Tổng hợp: `audit_so_duoc = 74`, `audit_ngoai_mau = {}`, `co = 233`, `khop = 62`, **`recall = 0,838` (`62/74`)**, **`precision_toi_thieu = 0,266` (`62/233`)**.
  - `100%` lỗi được đánh dấu có `recall = 1,000` ở `E2` (`26/26`), `E3` (`13/13`), `E8` (`8/8`); riêng `E7` đạt `recall = 0,556` (`15/27`) do các ca lệch tâm nhỏ hoặc `K1` mới tinh chỉnh một nửa (`12` ca `E7` còn lại nằm dưới ngưỡng khoảng cách của `R_TAM` và được bắt thủ công khi đối chiếu cụm điểm BEV + camera). `E6` ở `v2` có `audit = 0`, `co = 48`, `recall = null`, `precision_toi_thieu = 0,0` do toàn bộ hộp ma `E6` thật đã được dọn ở vòng 1.

**Phân loại `81` cờ còn giữ lại ở `v1` (`r2_L1..L5_K2.csv`, có căn cứ đối chiếu BEV + 7 camera):**
- `E1/R_HUONG`: **`0`** cờ (`L1..L5` sạch ngược đầu).
- `E8/R_KHUAT`: **`0`** cờ (toàn bộ `occluded` khớp mật độ tia LiDAR thực tế).
- `E3/R_SIZE`: **`0`** cờ.
- `E2/R_DAY`: **`35`** cờ (`L1: 6, L2: 7, L3: 5, L4: 9, L5: 8`) — toàn bộ là xe đậu trên nền vỉa hè nâng cao, dốc mặt đường nhẹ hoặc vùng xa ít điểm đất làm công thức mặt đất phẳng hiện hành (`v0`) báo giả (nguyên nhân chính của đề xuất `ĐX-01`, được kiểm chứng giữ nguyên đáy sát bánh xe trên camera).
- `E7/R_TAM`: **`20`** cờ (`L1: 8, L2: 3, L3: 2, L4: 5, L5: 2`) — xe dài/bị che khuất một phần nên điểm phản xạ LiDAR chỉ tụ ở một đầu hoặc một sườn, kéo tâm cụm điểm lệch so với tâm hình học thực của thân xe nhìn thấy trên 7 camera.
- `E6/R_MA_CANH_QUAN`: **`18`** cờ (`L1: 3, L2: 3, L3: 3, L4: 7, L5: 2`) — phương tiện thật có đường bao tiếp giáp cột đèn, bồn cây hoặc cọc chắn trên vỉa hè; giữ nguyên kích thước xe thật thay vì thu nhỏ sai quy cách.
- `E6/R_PTS`: **`6`** cờ (`L2: 1, L3: 2, L4: 1, L5: 2`) — xe hoặc người đi bộ thật ở cự ly `35–48 m` hoặc bị che một phần, nhìn rõ trên camera và có `>= 1` điểm LiDAR đúng vị trí nhưng ít hơn ngưỡng điểm cứng `min_pts`.
- `E3/R_KICHTHUOC_B43`: **`2`** cờ (`L1: 2`) — hai xe bán tải / tải nhẹ ngắn có kích thước thực gọn hơn ngưỡng dài tối thiểu cảnh báo B43, đã xác nhận đúng thân xe trên ảnh.

---

## 4. Kết luận chính (mỗi kết luận gắn số liệu kiểm chứng)

1. **Vòng 2 cắt giảm mạnh mật độ lỗi tác giả và hoàn tất chuẩn bị bản `v1` (`532` cuboid):** Mật độ lỗi `nguon_loi=T` toàn nhóm giảm **`68,4%`** từ **`1,012`** (`74/731`) xuống **`0,320`** (`17/532`), tỷ lệ đạt mục tiêu trung bình 5 thành viên đạt **`0,785`** (tương ứng **`5,49 / 7,00`** điểm cải thiện theo `RUBRIC.md`), đồng thời không còn lỗi `E1`, `E3` hay `E6` nào xuất phát từ `T`.
2. **Hoán đổi `K1`/`K2` theo `schedule_r2.csv` kết hợp cổng `checks.py` loại bỏ `92,3%` số ca lọt qua `K1`:** Số lỗi `PL+T` tồn sau lượt `K1` giảm từ **`182`** (`2,490 / 10` hộp) xuống **`14`** (`0,263 / 10` hộp), lỗi do chính `K1` gây ra giảm từ **`33`** xuống **`2`** (`E7`), đưa `E1`, `E2`, `E4`, `E6`, `E8` lọt sang `K2` về **`0`**.
3. **Cổng QC `checks.py` nâng `recall` từ `0,604` lên `0,838` và đưa toàn bộ cờ nghiêm trọng ở `v1` về `0`:** Ở vòng 2 (`script_eval_r2.json`), `checks.py` bắt `62/74` dòng audit (`recall = 0,838`, `precision_toi_thieu = 0,266`, đạt `1,000` ở `E2`, `E3`, `E8`), giảm tổng cờ trên dữ liệu từ **`163`** xuống **`81`** (`0` cờ `E1/R_HUONG`, `0` cờ `E8/R_KHUAT`, `0` cờ `R_SIZE`; `81` cờ còn lại thuộc vùng biên `E2=35`, `E7=20`, `E6=24`, `E3=2` đã kiểm đối chiếu 7 camera + BEV và mở đường chuẩn hóa qua `ĐX-01` ở `cr_form.csv`).
