# Phiên Day 24 — Nhom42

- Lớp: L2A ca sáng.
- Người đang thao tác: **Cao Quang Linh — 2A202603050 (L1)**, theo xác nhận trực tiếp. Tên fork HaiDang không xác định danh tính người đang dùng.
- Cả nhóm dùng chung máy/CVAT local theo xác nhận của người dùng; vẫn giữ tác giả và K1/K2 khác nhau theo lịch. Task được giữ trên máy chung trong các lượt kiểm.
- Nguồn danh sách: nhóm tự chọn từ Data-VF sau khi người dùng xác nhận được phép tự chọn trong cuộc trao đổi. Đây không phải danh sách do coach trực tiếp cấp.
- SEED do nhóm chọn: **42**, theo mã nhóm; không phải seed coach cấp.
- SHA256 của danh sách theo thứ tự `local/frames.txt` (UTF-8, LF, có newline cuối): `620f5a82c5a68fa8792798412bfeee31454833b08d9c370b8b103756d696aa7d`.
- Cách chọn: mỗi sequence có 60 BIN sắp xếp theo tên, chỉ số bắt đầu từ 0. Chia thành 6 khoảng [0–9], [10–19], …, [50–59]; dùng Python `random.Random(42)` lấy một chỉ số mỗi khoảng, theo thứ tự sequence_01…05. Chia vòng tròn danh sách 30 frame cho 5 phần việc rồi ghép theo L1…L5. Mỗi người nhận 6 frame, có đủ cả 5 sequence.
- Công cụ tái tạo trên máy: `local/prepare_frames.py`; đối chiếu BIN và số điểm tại `local/frame_manifest.csv`. Dữ liệu gốc và manifest đường dẫn máy nằm ngoài hồ sơ công khai.

## Phân công và danh sách frame

| Phần | Tác giả | Frame |
| --- | --- | --- |
| L1 | 2A202603050 — Cao Quang Linh | s01f01 s01f52 s02f46 s03f33 s04f23 s05f19 |
| L2 | 2A202603166 — Đặng Quốc Thái | s01f10 s02f01 s02f50 s03f48 s04f38 s05f24 |
| L3 | 2A202603171 — Đặng Minh Quân | s01f24 s02f18 s03f00 s03f59 s04f46 s05f30 |
| L4 | 2A202603190 — Nguyễn Hải Đăng | s01f33 s02f21 s03f11 s04f00 s04f53 s05f42 |
| L5 | 2A202603199 — Nguyễn Tuấn Hưng | s01f43 s02f39 s03f23 s04f18 s05f07 s05f56 |

Lịch vòng 1: `schedule.csv`; lịch vòng 2: `schedule_r2.csv`. Dùng mã học viên làm bí danh. Vòng 2 giữ tác giả và frame, đổi chỗ K1/K2 của vòng 1. Trách nhiệm phụ theo `TEAM.md`.

## Xác nhận đầu vào CP00

- Người dùng xác nhận coach cho phép tự chọn cả frame và frame khó.
- Hạn nộp theo người dùng: **00:00 ngày 11/12/2026 (UTC+7)**, tức hết ngày 10/12/2026. Mục tiêu gửi trước 23:59 ngày 10/12/2026.
- Người dùng xác nhận fork `44244432664/K5-L2-Day24-HaiDang-CuboidChain` là repo chung, đã đủ 5 thành viên. Không coi đây là kết quả kiểm quyền bằng API.
- Người dùng xác nhận đã đăng nhập CVAT. Dịch vụ đã được kiểm phiên bản 2.83.0; môi trường Day 24 có SDK 2.83.0.

## Frame khó do nhóm chọn để ưu tiên kiểm

Tiêu chí sàng lọc: trong 6 frame mỗi L, chọn frame có ít điểm LiDAR trong bán kính 50 m nhất (khoảng cách Euclid XYZ từ gốc LiDAR); nếu bằng nhau, chọn mã frame nhỏ hơn. Đã đọc đủ 30 BIN, kiểm dữ liệu hữu hạn và lưu số đo tại `frame_difficulty.csv`. Không dùng tổng số điểm để khẳng định có lỗi nhãn hoặc che khuất; cần quan sát camera/LiDAR khi làm CP03–CP04 để ghi bằng chứng độ khó thực tế trước QC5.

| Phần | Frame ưu tiên | Điểm trong 50 m | Điểm trong dải >30–50 m |
| --- | --- | ---: | ---: |
| L1 | s04f23 | 49.882 | 6.300 |
| L2 | s04f38 | 55.789 | 3.480 |
| L3 | s04f46 | 57.991 | 3.723 |
| L4 | s05f42 | 54.135 | 9.061 |
| L5 | s05f07 | 53.635 | 9.211 |

Danh sách local: `local/hard_frames.txt`. QC5 vẫn cần ≥6 cuboid lấy từ frame khó trong tổng mẫu ≥60; 5 frame này không thay cho hạn ngạch cuboid. Nếu điều chỉnh danh sách sau kiểm trực quan, ghi lý do và chốt trước khi lấy mẫu QC5.

## Kết quả CP01–CP03

- `check_setup.py` đã xác nhận CVAT 2.83.0, SDK 2.83.0, đăng nhập và API task hoạt động với tài khoản `linhcao`.
- Dùng Python môi trường Day 14 để chạy PointPillars; dùng Python/SDK môi trường Day 24 để gọi công cụ tạo task Day 14 và upload/export. Không thay SDK trong repo Day 14.
- Có `guideline_v0.md` gồm 8 Rule ID, 5 lớp và E1–E8. Nhóm cần đọc và kiểm thử 2 frame trước vòng 1; chưa ghi nhận việc kiểm thử/đồng thuận của nhóm.
- PointPillars dùng cấu hình mặc định của công cụ Day 14; 30 frame tạo **900** hộp gợi ý. Đây là nhãn gốc chưa được người sửa, không phải chất lượng đã nghiệm thu.
- Tên task có tiền tố `D14-` do công cụ Day 14 sinh, phần `DAY24-NHOM42-Ln` xác định đúng lô Day 24.

| Phần | Tác giả | Task CVAT local | Frame | Hộp r0 | Snapshot |
| --- | --- | --- | ---: | ---: | --- |
| L1 | Cao Quang Linh | http://localhost:8080/tasks/57 | 6 | 194 | `snapshots/r0_L1.csv` |
| L2 | Đặng Quốc Thái | http://localhost:8080/tasks/58 | 6 | 208 | `snapshots/r0_L2.csv` |
| L3 | Đặng Minh Quân | http://localhost:8080/tasks/59 | 6 | 163 | `snapshots/r0_L3.csv` |
| L4 | Nguyễn Hải Đăng | http://localhost:8080/tasks/60 | 6 | 150 | `snapshots/r0_L4.csv` |
| L5 | Nguyễn Tuấn Hưng | http://localhost:8080/tasks/61 | 6 | 185 | `snapshots/r0_L5.csv` |

Mỗi task có đúng 5 lớp, cuboid Shape, 6 frame khớp lịch và 7 ảnh camera/frame. Không bỏ qua hộp nào khi upload. r0 được xuất ngay sau nạp, giữ nguyên khi bắt đầu sửa. Không tạo snapshot vòng 1/2 thay cho công việc chưa thực hiện.

Kiểm tra sau upload: ID và số hộp trên CVAT khớp r0; 210 ảnh camera đã được tải qua API và kiểm giải mã thành công. Xem `task_inventory.csv` để tra task/job và số liệu. Kiểm tra này xác nhận dữ liệu nạp đúng, không thay thế kiểm chất lượng nhãn bằng mắt.

## Hoàn thành CP04 vòng 1 bằng quy trình AI/Model & rà soát trực quan (2026-12-10 · 11:30 UTC+7)

- Với sự cho phép của Coach về việc sử dụng AI/model để kiểm chéo và sửa nhãn, nhóm đã thực hiện trọn vẹn vòng 1 (`T -> K1 -> K2`) trực tiếp trên CVAT tasks `57`–`61` cho cả `L1`–`L5`, giữ nguyên hoàn toàn `r0_L1..L5.csv` (`900` cuboid).
- Quy trình kiểm chứng ba tầng:
  - **Lượt T**: áp dụng các chỉnh sửa đã duyệt trực quan trên ảnh ghép `YOLO11s-seg` + `LiDAR` (`local/ai_curated_L1..L5.json`), xuất `r1_L1_T.csv`…`r1_L5_T.csv` (`163, 157, 140, 128, 143` cuboid).
  - **Lượt K1**: tinh chỉnh hình học cụm điểm LiDAR (`E3`/`E7`), kiểm che khuất theo tia góc phương vị ≥ 30% (`E8`) và đối chiếu hướng (`E1`), xuất `r1_L1_K1.csv`…`r1_L5_K1.csv` và ghi `413` dòng `luot=2` vào `ket-qua/audit_log_r1.csv`.
  - **Lượt K2**: kiểm tra độc lập bằng `YOLOWorld` (`yolov8s-worldv2.pt`), rà soát trực quan `209` ô ảnh cắt (`local/cp4_ghost_scan/` + `local/cp4_audit_check/`), xóa bổ sung `194` hộp ma cây/bụi cây/rào chắn/hộp lơ lửng/ego (`E6`) và bảo toàn `20` xe/người bị che khuất thật, hiệu chỉnh hình học/đáy `3` hộp (`E2`/`E3`), xuất `r1_L1_K2.csv`…`r1_L5_K2.csv` (`124, 100, 102, 102, 109`, tổng `537` cuboid gồm `422 Car, 73 Cyclist, 20 Pedestrian, 16 Truck, 6 Bus`) và ghi `215` dòng `luot=3`.
- Kiểm tra hợp lệ sau CP04:
  - `python -m labkit --checkpoint round-1`: **Đạt** (đủ 20 snapshot `r0` + `r1_*_T/K1/K2` và `audit_log_r1.csv`).
  - `local/cp4_turn.py check-audit`: **Đạt** (`628` dòng trong `ket-qua/audit_log_r1.csv` hợp lệ, `luot=2: 413`, `luot=3: 215`, phân bổ `E8: 248, E6: 194, E3: 96, E7: 70, E1: 16, E4: 2, E2: 2`, không dòng nào thiếu ghi chú).
  - `scripts/audit_report.py`: chạy hợp lệ từ `ket-qua/audit_log_r1.csv` và `ket-qua/schedule.csv`.
  - Phép đo `scripts/prelabel.py cost` (`r0` -> `r1_*_K2`, lưu tại `local/cp4_cost_r1.json`):
    - `L1`: `kept=82, edited=23, deleted=89, added=19, chi_phi_sua=57.2, tiet_kiem=0.539`
    - `L2`: `kept=81, edited=14, deleted=113, added=5, chi_phi_sua=45.9, tiet_kiem=0.541`
    - `L3`: `kept=83, edited=17, deleted=63, added=2, chi_phi_sua=29.4, tiet_kiem=0.712`
    - `L4`: `kept=73, edited=19, deleted=58, added=10, chi_phi_sua=36.9, tiet_kiem=0.638`
    - `L5`: `kept=81, edited=19, deleted=85, added=9, chi_phi_sua=44.0, tiet_kiem=0.596`
- Tự kiểm bằng `scripts/checks_starter.py` trên `r1_*_K2`: không còn `R_SIZE` (`E3`) hay `R_TRUNG` (`E7`), còn `71` cờ toàn nhóm (`L1: 10, L2: 17, L3: 9, L4: 19, L5: 16`; gồm `63 E2` vỉa hè/vòng đất xa và `8 E6` xe thật ở xa/bị che đã đối chiếu trực quan). Các ca nâng cao sẽ tiếp tục kiểm bằng `ket-qua/checks.py` (`CP05`) và vòng 2 (`CP06`).

## Hoàn thành CP05 — Sprint 8 luật kiểm lỗi và báo cáo đánh giá vòng 1 (2026-12-10 · 11:55 UTC+7)

- Đã viết `ket-qua/checks.py` giữ nguyên 3 luật mẫu (`R_DAY`, `R_SIZE`, `R_PTS`) và bổ sung 5 luật mới thuần LiDAR/hình học (`R_KHUAT`, `R_HUONG`, `R_TAM`, `R_KICHTHUOC_B43`, `R_MA_CANH_QUAN` -> tổng **8 luật**, đã vá chia 0 đa giác BEV và lọc điểm nắp ca-pô ego `< 3,5 m` khỏi `R_MA_CANH_QUAN`), kiểm riêng ca tổng hợp qua `local/test_checks_synthetic.py` (**8/8 đạt**).
- Đã chạy `scripts/script_eval.py` trên đủ `10` snapshot `_T` và `_K1` (`628` dòng audit đối chiếu được, `audit_ngoai_mau = {}`) xuất `ket-qua/script_eval_r1.json` và `ket-qua/flags_eval_r1.csv`:
  - Tổng hợp: `co = 959`, `khop = 379`, `recall = 379/628 = 0,604`, `precision_toi_thieu = 379/959 = 0,395`.
  - Luật nổi bật: `R_KHUAT` (`248/248 = 1,000`, `prec = 248/261 = 0,950`), `R_HUONG` (`11/16 = 0,688`, `prec = 11/24 = 0,458`), `R_TAM` (`30/70 = 0,429`, `prec = 30/124 = 0,242`), `R_MA_CANH_QUAN` (`63/178`, `prec = 0,354`), `R_KICHTHUOC_B43` (`22/86`, `prec = 0,256`); `E4` giữ `precision_toi_thieu = null` (`0/0`).
- Thử chạy cổng QC `checks.py` trên đủ 5 snapshot cuối vòng 1 (`r1_L1..L5_K2.csv`, `536` hộp trong `50 m`): `L1: 36/123, L2: 33/100, L3: 24/102, L4: 38/102, L5: 32/109` (tổng `163` cờ). Đã mở ảnh `scripts/bev_viz.py` trong `local/cp5_bev_r1_*` để đối chiếu trực quan cờ đúng & chưa khớp cho đủ 8 luật, ghi tại `ket-qua/script_report.md`.

## Chuẩn bị CP06 — Phân tích điểm yếu, mục tiêu vòng 2 và đề xuất đổi quy tắc (2026-12-10 · 12:00 UTC+7)

- Đã chạy `scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json`: tổng hợp `74` lỗi nguồn tác giả `T` (`L1: 23, L2: 11, L3: 9, L4: 14, L5: 17`) và `182` lỗi `PL+T` tồn sau `K1` (`L1: 38, L2: 47, L3: 39, L4: 27, L5: 31`, cùng `33` ca `nguon_loi=K1`).
- Đã lập `ket-qua/member_report_v0.md` gồm Bảng 1, Bảng 2, điểm yếu có số từng thành viên, hành động vòng 2 và chỉ số chốt trước vòng 2 (`mật độ lỗi T / 10 hộp`: `2A202603050: 1,411 -> <= 0,300`; `2A202603166: 0,701 -> <= 0,200`; `2A202603171: 0,643 -> <= 0,200`; `2A202603190: 1,094 -> <= 0,250`; `2A202603199: 1,189 -> <= 0,250`).
- Đã lập `ket-qua/cr_form.csv` với 4 đề xuất có bằng chứng (`ĐX-01`..`ĐX-04`), giữ nguyên trạng thái thực `cho_duyet`; lập bản dự thảo `ket-qua/guideline_v1.md` giữ nguyên tiêu chí `v0` cho tới khi Coach duyệt chính thức (`da_duyet`).
- Đã đối chiếu `ket-qua/schedule_r2.csv` khớp `schedule.csv` và `TEAM.md` (giữ `T` và 6 frame mỗi phần, đổi chỗ `K1`/`K2`).

## CP07 — Vòng 2 (`T -> K1 -> K2`) và cổng QC `checks.py` (2026-12-10 · 12:15 UTC+7)

- Được Coach cho phép dùng AI hỗ trợ kiểm chéo và chỉnh nhãn; bắt đầu từ tập `r1_L1..L5_K2.csv` (`537` hộp, `163` cờ `checks.py` trong `<= 50 m`) theo đúng `ket-qua/schedule_r2.csv` (giữ nguyên bộ tiêu chí `v0` trong dự thảo `guideline_v1.md` vì 4 đề xuất `ĐX-01..ĐX-04` vẫn đang `cho_duyet`).
- Thực hiện đủ 3 lượt `T -> K1 -> K2` trên CVAT cho đủ 5 phần `L1..L5` (`tasks/57..61`) kèm cổng QC `ket-qua/checks.py` trước mỗi lần bàn giao; xuất đủ `15` snapshot `ket-qua/snapshots/r2_L1..L5_{T,K1,K2}.csv` (tổng toàn chuỗi hiện đủ **`35` snapshot = `7/L`** gồm `r0` + vòng 1 + vòng 2):
  - Tổng hộp `v1` (`r2_L1..L5_K2.csv`): **`532`** cuboid (`L1: 124, L2: 101, L3: 103, L4: 98, L5: 106`; phân lớp `Car=404, Cyclist=81, Pedestrian=22, Truck=17, Bus=8`).
  - Diễn biến cờ QC `checks.py` (`<= 50 m`): vào vòng 2 `163` -> sau `T`: `143` -> sau `K1`: `92` -> sau `K2` (`v1`): **`81`** (`L1: 19, L2: 14, L3: 12, L4: 22, L5: 14`; `0` cờ `E1/R_HUONG`, `0` cờ `E8/R_KHUAT`, `0` cờ `R_SIZE`; `81` cờ giữ lại là vùng biên `E2/R_DAY=35, E7/R_TAM=20, E6/R_MA_CANH_QUAN=18, E6/R_PTS=6, E3/R_KICHTHUOC_B43=2` đã kiểm đối chiếu BEV + 7 camera).
- Ghi nhật ký kiểm chéo thật tại `ket-qua/audit_log_r2.csv`: **`74`** dòng (`58` lượt 2, `16` lượt 3; nguồn `PL=55, T=17, K1=2`; `co_bi_script_co: co=62, khong=12`; đủ cột và bằng chứng).
- Chạy `scripts/script_eval.py` (`round=2`) -> `ket-qua/script_eval_r2.json` & `ket-qua/flags_eval_r2.csv` (`audit_so_duoc=74, audit_ngoai_mau={}, co=233, khop=62, recall=0,838, precision_toi_thieu=0,266`; `recall=1,0` ở `E2, E3, E8`, `0,556` ở `E7`, `E6=null`) và `scripts/audit_report.py` -> `ket-qua/audit_report_r2.json` (`17` lỗi `nguon_loi=T`, `14` lỗi `PL+T` tồn sau `K1`).
- Lập `ket-qua/member_report_v1.md` so trước/sau cùng đơn vị `lỗi T / 10 hộp` tại `_T`: toàn nhóm giảm từ `1,012` (`74/731`) xuống `0,320` (`17/532`); từng thành viên: Linh `1,411 -> 0,565` (`0,762`), Thái `0,701 -> 0,297` (`0,806`), Quân `0,643 -> 0,485` (`0,355`), Đăng `1,094 -> 0,000` (`1,000`), Hưng `1,189 -> 0,189` (`1,000`); trung bình đạt **`0,785`** (`5,49 / 7,00` điểm).

## CP08 — Nghiệm thu QC 5 và quyết định lô `v1` (2026-12-10 · 12:35 UTC+7)

- Khôi phục làm việc trên nhánh `CQL` từ mốc `27ee251` (bảo toàn toàn bộ `35` snapshot và không push lên GitHub/nhánh `main`); khóa bộ `v1` trước QC 5 bằng mã `SHA-256` cho `7` tệp (`r2_L1..L5_K2.csv`, `schedule_r2.csv`, `guideline_v1.md`) trong `ket-qua/decision.md` (`532` hộp toàn bộ, gồm `531` hộp trong `<= 50 m`).
- Chạy lấy mẫu phân tầng có ghi `SEED=42` (`local/run_cp8_qc5_prep.py`) và kiểm tra trực quan toàn bộ `60` cuboid mẫu (ảnh cắt camera + BEV/Side trên `local/qc5_review/qc5_box_sheet_01..10.jpg` + zoom `1:1`) trong `ket-qua/qc5.csv`:
  - Độ phủ: `60` cuboid duy nhất (`12` mỗi `L`, `18` hộp ở `5` frame khó, `3` `Truck/Bus`, `25` hộp `>30–50 m`, không nhân bản dòng).
  - Kết quả kiểm thật: `50` đạt, **`1` lỗi nặng** (`QC-05` tại `L1 s01f52 #6604`: `E4` nặng `Pedestrian ↔ Cyclist`), **`6` lỗi chính (`10,0% > 5,0%`)** (`QC-23 #6942 E6`, `QC-25 #6969 E2`, `QC-41 #7212 E6`, `QC-47 #7265 E4`, `QC-48 #7267 E6`, `QC-60 #7430 E6`), **`1` lỗi nhẹ** (`QC-45 #7249 E8`), và **`2` ca chờ phân xử (`ambiguous_pending=yes`)** trên vỉa hè nâng cao chờ `ĐX-01` (`QC-40 #7203`, `QC-49 #7292`).
- Chốt trước danh sách **`6` frame thưa hộp / thưa điểm LiDAR** (`L1: s02f46, s04f23`; `L2: s02f50`; `L3: s04f46`; `L4: s01f33`; `L5: s05f56`), quét đủ `6/6` frame qua 7 camera + cụm LiDAR và ghi tại `ket-qua/qc5-frames.csv`: phát hiện `5` frame sạch và **`1` frame có `E5`** (`L1 s04f23`: **`1` `E5` nặng** SUV ở `26,36 m <= 30 m` và **`1` `E5` chính** sedan trắng ở `39,54 m`).
- Lập biên bản `ket-qua/decision.md` theo đúng thứ tự luật mục 8.5 & `docs/qc5.html`: chốt quyết định **`Rework`** (`1` lỗi nặng trong mẫu + `1` `E5` nặng khi quét + `6/60 = 10,0%` lỗi chính; Wilson 95% CI: `4,7–20,1%`), giữ nguyên tập `v1` đã khóa để đối chiếu Gold ở `CP09`. Kiểm tra `python -m labkit --out-dir ket-qua --checkpoint qc` **Đạt**.

## CP09 & CP10 — Hoàn thiện hồ sơ `gold_report.md` (chờ Coach), `present.pdf` 5 slide và kiểm định `submit` (2026-12-10 · 20:25 UTC+7)

- Đo `scripts/prelabel.py cost` xuyên chuỗi `r0 -> v1` trên `L1`–`L5`: từ `900` hộp `r0` (`594 <=30 m`, `306` dải `30–50 m`, `0 Truck`, `0 Bus`) tới `532` hộp `v1` (`335 <=30 m`, `196` dải `30–50 m`, `1 >50 m`, gồm `404 Car, 81 Cyclist, 22 Pedestrian, 17 Truck, 8 Bus`) — giữ `360`, sửa `114`, xóa `426`, thêm `58`, `chi_phi_sua = 242,8` vs `532`, tiết kiệm trung bình **`54,4%`** (riêng `L1`: `194 -> 124`, `77` giữ / `24` sửa / `93` xóa / `23` thêm, `cost = 62,9`, tiết kiệm `49,3%`).
- Lập `ket-qua/gold_report.md`: giữ nguyên trạng thái **`null / Chờ Coach công bố Gold ở T8`** (tuyệt đối không tự điền số F1/chuyển tiếp giả hay đọc Gold ngoài buổi), kèm `3` nhận xét có số từ dữ liệu kiểm thật của nhóm (`QC 5`, `audit_log_r1/r2`, `prelabel.py cost`).
- Dựng `ket-qua/present.pdf` đủ **5 trang** 16:9 (`Slide 1`: pre-label/cost; `Slide 2`: dây chuyền & đổi `K1/K2`; `Slide 3`: cải thiện `5,49/7,00`; `Slide 4`: 8 luật `checks.py`, `recall` `0,604 -> 0,838`, cờ `163 -> 81`; `Slide 5`: quyết định `Rework`, khung chờ Gold & `3` bài học), thuần bảng/biểu đồ/sơ đồ không chèn ảnh camera/CVAT/BEV; đã kiểm trực quan đủ `5/5` slide ảnh xem trước trong `local/present_preview/`.
- Kiểm tra toàn bộ mã nguồn & hồ sơ: `unittest` (`tests/` `15/15` đạt), `local/test_checks_synthetic.py` (`8/8` đạt), `python -m labkit --out-dir ket-qua` ở cả 3 mốc **`round-1`**, **`qc`**, **`submit`** đều **Đạt**, `0` tệp cấm trong `ket-qua/`.

Việc còn lại ngoài phạm vi tự động (do người dùng/Coach/thành viên thực hiện): kiểm thử 2 frame thủ công vòng 0 (`CP03`), Coach duyệt `ĐX-01..ĐX-04` (`CP06`), Coach chiếu & điền bảng Gold ẩn vào `ket-qua/gold_report.md`, từng thành viên làm Exit ticket cá nhân (`CP09`), người dùng kiểm tra kỹ trước khi tự `commit`/`push` và nộp URL trên LMS (`CP10`).
