# Báo cáo điểm yếu v0 · Nhóm Nhom42

Nguồn: `ket-qua/audit_log_r1.csv` (`628` dòng kiểm chéo gồm `413` dòng lượt 2 và `215` dòng lượt 3; nguồn `PL=521`, `T=74`, `K1=33`), `ket-qua/audit_report_r1.json` và `ket-qua/script_report.md`. Báo cáo phản ánh số liệu khách quan theo vai trò và mã lỗi, không xếp hạng người kiểm.

## Bảng 1 · Mã lỗi × tác giả (nguồn `T` trong `audit_report_r1.json`)

| Tác giả (vai `T`) | Phần | Số hộp ở `_T` | `E1` | `E2` | `E3` | `E4` | `E5` | `E6` | `E7` | `E8` | Tổng lỗi `T` | Mật độ (`lỗi/10 hộp`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2A202603050` — Cao Quang Linh | `L1` | 163 | 2 | 0 | 11 | 0 | 0 | 6 | 2 | 2 | **23** | **1,411** (`23/163`) |
| `2A202603166` — Đặng Quốc Thái | `L2` | 157 | 0 | 0 | 4 | 0 | 0 | 6 | 0 | 1 | **11** | **0,701** (`11/157`) |
| `2A202603171` — Đặng Minh Quân | `L3` | 140 | 1 | 0 | 2 | 0 | 0 | 5 | 0 | 1 | **9** | **0,643** (`9/140`) |
| `2A202603190` — Nguyễn Hải Đăng | `L4` | 128 | 0 | 0 | 6 | 0 | 0 | 5 | 0 | 3 | **14** | **1,094** (`14/128`) |
| `2A202603199` — Nguyễn Tuấn Hưng | `L5` | 143 | 0 | 0 | 5 | 0 | 0 | 10 | 1 | 1 | **17** | **1,189** (`17/143`) |
| **Tổng toàn nhóm (`L1`–`L5`)** | — | **731** | **3** | **0** | **28** | **0** | **0** | **32** | **3** | **8** | **74** | **1,012** (`74/731`) |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`K1` bỏ sót ở lượt 2, `K2` bắt ở lượt 3)

Ghi chú phân rã theo `audit_report_r1.json`: `loi_con_ton_sau_k1` đếm các lỗi gốc `PL` + `T` tồn qua `K1` (`182` ca); cột **Chưa xóa/sửa dứt điểm tại `K1`** đếm `33` ca `nguon_loi = K1` ở lượt 3 (chủ yếu hộp ma `E6` mà `K1` chỉ chỉnh hình học/độ che khuất nhưng chưa xóa).

| Người kiểm (`K1` vòng 1) | Phần kiểm | Hộp ở `_K1` | `E1` | `E2` | `E3` | `E4` | `E6` (`PL+T`) | Tổng bỏ lọt (`PL+T`) | Sửa chưa đạt tại `K1` (`nguon_loi=K1`, `E6`) | Tỷ lệ bỏ lọt (`lỗi/10 hộp`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `2A202603166` — Đặng Quốc Thái | `L1` | 163 | 4 | 0 | 0 | 1 | 33 | **38** | 6 | **2,331** (`38/163`) |
| `2A202603171` — Đặng Minh Quân | `L2` | 157 | 3 | 1 | 0 | 0 | 43 | **47** | 14 | **2,994** (`47/157`) |
| `2A202603190` — Nguyễn Hải Đăng | `L3` | 140 | 4 | 1 | 0 | 1 | 33 | **39** | 5 | **2,786** (`39/140`) |
| `2A202603199` — Nguyễn Tuấn Hưng | `L4` | 128 | 3 | 0 | 1 | 0 | 23 | **27** | 3 | **2,109** (`27/128`) |
| `2A202603050` — Cao Quang Linh | `L5` | 143 | 2 | 0 | 0 | 0 | 29 | **31** | 5 | **2,168** (`31/143`) |
| **Tổng lượt `K1` vòng 1** | — | **731** | **16** | **2** | **1** | **2** | **161** | **182** | **33** | **2,490** (`182/731`) |

## Bảng 3 · Mỗi thành viên một điểm yếu, hành động và mục tiêu vòng 2

Thống nhất đơn vị đo hai vòng trên cùng định nghĩa để so sánh ở `member_report_v1.md`: **mật độ lỗi nguồn tác giả (`nguon_loi=T` ở vòng 2, `lỗi / 10 hộp` tại bản `_T` của chính phần việc `L<n>` mà thành viên giữ nguyên ở cả hai vòng)**, kèm theo theo dõi riêng tổng lỗi bỏ lọt khi đổi chéo `K1`/`K2` theo `schedule_r2.csv`.

| Thành viên | Điểm yếu chính (có số liệu vòng 1) | Hành động cụ thể và đo được ở vòng 2 | Chỉ số & mục tiêu vòng 2 (`lỗi T / 10 hộp`) |
| --- | --- | --- | --- |
| `2A202603050` — Cao Quang Linh (`T` ở `L1`, `K1` vòng 2 ở `L4`) | Ở vai `T` (`L1`), lỗi `E3` chiếm `11/23` lỗi tác giả (`11/163 = 0,675` `E3/10 hộp`) và tổng lỗi `T` là `23/163 = 1,411` lỗi/10 hộp; khi kiểm `K1` ở `L5` còn lọt `29` ca `E6` (`2,168/10 hộp`). | Trước khi lưu `r2_L1_T`, chạy `checks.py` kiểm `R_KICHTHUOC_B43` & `R_SIZE` cho mọi xe mới/đổi lớp và đối chiếu đủ 7 camera trước khi chuyền. | Vòng 1: **`1,411`** (`23/163`) -> Mục tiêu vòng 2: **`<= 0,300`** |
| `2A202603166` — Đặng Quốc Thái (`T` ở `L2`, `K1` vòng 2 ở `L5`) | Ở vai `T` (`L2`), lỗi `E6` và `E3` chiếm `10/11` lỗi tác giả (`6 E6 + 4 E3`, tổng `11/157 = 0,701/10 hộp`); khi kiểm `K1` ở `L1` lọt `4` ca ngược hướng `E1`, `1 E4` và `33 E6` (`38/163 = 2,331/10 hộp`). | Rà bắt buộc toàn bộ vùng cây/bụi cây giải phân cách trên 7 cam trước khi lưu `r2_L2_T` và chạy `R_HUONG` ở vai `K1` tại `L5`. | Vòng 1: **`0,701`** (`11/157`) -> Mục tiêu vòng 2: **`<= 0,200`** |
| `2A202603171` — Đặng Minh Quân (`T` ở `L3`, `K1` vòng 2 ở `L1`) | Ở vai `T` (`L3`), `5/9` lỗi tác giả là hộp ma `E6` (`9/140 = 0,643/10 hộp`); khi kiểm `K1` ở `L2` bỏ lọt `43` ca `E6` cây/bụi cây và `14` hộp `K1` chỉnh nhưng chưa xóa (`47/157 = 2,994/10 hộp`). | Áp cổng QC `checks.py` (`R_MA_CANH_QUAN`, `R_DAY`) trên `r2_L3_T` và đối chiếu BEV + camera khi kiểm `L1` ở vai `K1`. | Vòng 1: **`0,643`** (`9/140`) -> Mục tiêu vòng 2: **`<= 0,200`** |
| `2A202603190` — Nguyễn Hải Đăng (`T` ở `L4`, `K1` vòng 2 ở `L2`) | Ở vai `T` (`L4`), `E3` (`6`) và `E6` (`5`) chiếm `11/14` lỗi tác giả (`14/128 = 1,094/10 hộp`); khi kiểm `K1` ở `L3` còn lọt `4` ca `E1`, `1 E4`, `1 E2` và `33 E6` (`39/140 = 2,786/10 hộp`). | Kiểm đủ 3 chiều kích thước xe tải/xe van (`#7278`) trên Side/BEV và kiểm `R_HUONG` cùng làn cho mọi xe trên `r2_L4_T` & `L2`. | Vòng 1: **`1,094`** (`14/128`) -> Mục tiêu vòng 2: **`<= 0,250`** |
| `2A202603199` — Nguyễn Tuấn Hưng (`T` ở `L5`, `K1` vòng 2 ở `L3`) | Ở vai `T` (`L5`), hộp ma `E6` chiếm `10/17` lỗi tác giả và tổng lỗi `T` là `17/143 = 1,189/10 hộp`; khi kiểm `K1` ở `L4` còn lọt `23 E6`, `3 E1` và `1 E3` (`27/128 = 2,109/10 hộp`). | Chạy `checks.py` rà cây/bồn hoa ở các frame nhiều cây (`s02f39`, `s05f56`) trước khi xuất `r2_L5_T`, xóa dứt điểm thay vì giữ hộp nghi ngờ. | Vòng 1: **`1,189`** (`17/143`) -> Mục tiêu vòng 2: **`<= 0,250`** |

## Bảng 4 · Lỗi lặp lại cả nhóm -> đề xuất đổi quy tắc đã gửi (`cr_form.csv`)

| Mã lỗi lặp lại | Số lần ở vòng 1 | Quy tắc gây ra / lỗ hổng | Mã đề xuất (`cr_form.csv`) |
| --- | ---: | --- | --- |
| `E2` (cờ nhầm ở vỉa hè nâng cao) | 258 cờ dư (`precision 2/260`), `2` ca `E2` lọt `K1` | `R-NHOM42-04` chưa phân biệt nền nâng vỉa hè/làn xe đạp với mặt đường vành 4 m | `ĐX-01` (đang `cho_duyet`) |
| `E6` (hộp ma cây/bụi cây/ego sót qua T & K1) | `194` ca sót tới `K2` (`32` từ `T`, `162` từ `PL/K1`) | `R-NHOM42-08` chưa bắt buộc đối chiếu 7 camera cho vùng cây/ego `< 3,6 m` ngay ở T/K1 | `ĐX-02` (đang `cho_duyet`) |
| `E1` (ngược đầu 180° trên cùng làn) | `16` ca lọt qua cả `T` và `K1` tới `K2` | `R-NHOM42-03` chưa bắt buộc kiểm đối chiếu mũi tên `+X` theo xe cùng làn | `ĐX-03` (đang `cho_duyet`) |
| `E3`/`E4` (`Truck`/`Bus` chưa nới kích thước đủ) | `28` `E3` từ `T`, `2` `E4` + `1` `E3` sót sang `K2` | `R-NHOM42-05` & `R-NHOM42-06` chưa gắn hành động kéo đủ thân xe tải/buýt ngay khi đổi lớp | `ĐX-04` (đang `cho_duyet`) |

## Lưu ý quy trình

- Kết luận trên gắn liền với số liệu thực tế từ `audit_log_r1.csv`, `audit_report_r1.json` và `script_report.md`, không dùng để xếp hạng cá nhân.
- Ở vòng 2 (`schedule_r2.csv`), `T` và danh sách 6 frame của từng người giữ nguyên, chỉ đổi chỗ hai vai `K1`/`K2` (`L1: K1=2A202603171, K2=2A202603166`; `L2: 2A202603190/2A202603171`; `L3: 2A202603199/2A202603190`; `L4: 2A202603050/2A202603199`; `L5: 2A202603166/2A202603050`).
- Chỉ các đề xuất đổi quy tắc được Coach duyệt (`da_duyet`) mới được áp dụng trong vòng 2; đề xuất `cho_duyet` giữ nguyên quy tắc `v0` và gắn cờ phân xử nếu gặp ca biên.
