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

## Hoàn thành CP04 vòng 1 bằng quy trình AI/Model có kiểm chứng (2026-12-10 · 11:20 UTC+7)

- Với sự cho phép của Coach về việc sử dụng AI/model để kiểm chéo và sửa nhãn, nhóm đã thực hiện trọn vẹn vòng 1 (`T -> K1 -> K2`) trực tiếp trên CVAT tasks `57`–`61` cho cả `L1`–`L5`, giữ nguyên hoàn toàn `r0_L1..L5.csv` (`900` cuboid).
- Quy trình kiểm chứng ba tầng:
  - **Lượt T**: áp dụng các chỉnh sửa đã duyệt trực quan trên ảnh ghép `YOLO11s-seg` + `LiDAR` (`local/ai_curated_L1..L5.json`), xuất `r1_L1_T.csv`…`r1_L5_T.csv` (`163, 157, 140, 128, 143` cuboid).
  - **Lượt K1**: tinh chỉnh hình học cụm điểm LiDAR (`E3`/`E7`), kiểm che khuất theo tia góc phương vị ≥ 30% (`E8`) và đối chiếu hướng (`E1`), xuất `r1_L1_K1.csv`…`r1_L5_K1.csv` và ghi `413` dòng `luot=2` vào `ket-qua/audit_log_r1.csv`.
  - **Lượt K2**: kiểm tra độc lập bằng `YOLOWorld` (`yolov8s-worldv2.pt`), ngưỡng kích thước `R_SIZE` (`E3`) và hướng cùng làn (`E1`), xuất `r1_L1_K2.csv`…`r1_L5_K2.csv` (`163, 157, 140, 128, 143`, tổng `731` cuboid) và ghi `18` dòng `luot=3`.
- Kiểm tra hợp lệ sau CP04:
  - `python -m labkit --checkpoint round-1`: **Đạt** (đủ 20 snapshot `r0` + `r1_*_T/K1/K2` và `audit_log_r1.csv`).
  - `local/cp4_turn.py check-audit`: **Đạt** (`431` dòng trong `ket-qua/audit_log_r1.csv` hợp lệ, khớp `schedule.csv` và ID của bản ngay trước lượt kiểm).
  - Phép đo `scripts/prelabel.py cost` (`r0` -> `r1_*_K2`):
    - `L1`: `kept=109, edited=34, deleted=51, added=20, chi_phi_sua=52.3, tiet_kiem=0.679`
    - `L2`: `kept=119, edited=31, deleted=58, added=7, chi_phi_sua=39.9, tiet_kiem=0.746`
    - `L3`: `kept=111, edited=27, deleted=25, added=2, chi_phi_sua=23.0, tiet_kiem=0.836`
    - `L4`: `kept=91, edited=26, deleted=33, added=11, chi_phi_sua=33.9, tiet_kiem=0.735`
    - `L5`: `kept=100, edited=33, deleted=52, added=10, chi_phi_sua=42.1, tiet_kiem=0.706`
- Tự kiểm bằng `scripts/checks_starter.py` trên `r1_*_K2`: không còn cờ `R_SIZE` (`E3`) hay `R_TRUNG` (`E7`), chỉ còn `E2` (vỉa hè/vòng đất xa) và ít ca `E6` (`L1:24, L2:35, L3:25, L4:26, L5:23`). Rà soát trực quan các ảnh ghép cuối (`local/cp4_final_mosaics/`) ghi nhận một số ca biên còn lại (ví dụ hộp `#6933` sát thân xe ở `s04f38`, `#7471` ở `50.18 m` tại `s01f52`, bụi cây/xe buýt ngắn ở `s03f33`) để tiếp tục viết luật trong `ket-qua/checks.py` (`CP05`) và xử lý dứt điểm ở vòng 2 (`CP06`).

Chưa hoàn thành `CP05` (`checks.py` và `script_eval.py`), vòng 2 (`CP06`), `QC5`, `gold_team` và nghiệm thu cuối (`CP07`–`CP10`).
