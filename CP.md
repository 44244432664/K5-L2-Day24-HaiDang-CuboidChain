# CP — Checklist thực hiện Day 24 CuboidChain

Tích `[x]` khi đã làm và có bằng chứng thật. Làm theo CP00 → CP10; các lệnh chạy trong PowerShell tại repo Day 24, trừ đoạn ghi rõ chạy ở Day 14. Đây là hướng dẫn thực hiện, không phải hồ sơ đã hoàn thành.

**Cập nhật máy phục hồi 10/12/2026:** task gốc 57–61 không có trên server máy này; đã dựng task 41–45 từ đúng snapshot r1 K2 và 30 frame, giữ ánh xạ ID. Đã xuất 15 snapshot r2 thật và lưu 1 Bus ở K1 L4. Coach chưa duyệt CR và chỉ xem sau nộp theo xác nhận người dùng; giữ nguyên nội dung v0 trong guideline v1. Có mẫu QC5 60 hộp, memo **Hold**, báo cáo và PDF 5 trang. Checker `qc`/`submit` đạt cấu trúc; điều đó không đánh dấu xong kiểm chất lượng, coach approval, Gold hoặc bài cá nhân. Xem `ket-qua/QUAN_LY_LAB.md` và `ket-qua/decision.md`. Các đường dẫn/phiên bản CVAT trong ghi chú cũ là lịch sử máy trước; máy này chạy 2.84.0.

**Nhánh bàn giao theo yêu cầu mới:** chỉ `dang`, không push `main`. Tóm tắt hồ sơ ở `ket-qua/HANDOVER.md`. Các ô liên quan người ký, kiểm chất lượng chưa xác minh, Gold hoặc bài cá nhân tiếp tục để mở; việc công bố hồ sơ Hold không làm các mục đó tự hoàn thành.

## Repo này yêu cầu làm gì?

Bạn dùng CVAT để sửa nhãn hộp 3D (cuboid) do PointPillars gợi ý, chuyển qua hai người kiểm, viết script bắt lỗi, làm lại một vòng rồi quyết định có giao lô hay không. Kết quả nộp là hồ sơ trong `ket-qua/` và link fork Public trên LMS.

- T = tác giả; K1 = người kiểm lần 1; K2 = người kiểm lần 2. Ba vai của một phần việc phải là ba người khác nhau.
- Nhóm có 3–5 người, mỗi người phụ trách một phần L1…LN gồm 6 frame riêng. Vòng 2 giữ tác giả/frame và đổi chỗ K1/K2.
- `r0` = pre-label gốc; các bản `r1_L<n>_K2.csv` = nhãn v0; các bản `r2_L<n>_K2.csv` = nhãn v1.
- Phần code chính bạn cần bổ sung là `ket-qua/checks.py`: từ 3 luật mẫu thành ít nhất 6 luật. Phần lớn công việc còn lại là kiểm nhãn và ghi bằng chứng.

**Cập nhật CP00–CP03:** đã chuẩn bị đầu vào, kiểm đăng nhập/API task, lập lịch và tạo đủ 5 task với 900 pre-label cùng snapshot r0. Người đang thao tác là **Cao Quang Linh (L1)**; cả nhóm dùng chung máy theo xác nhận. Xem task ID và số hộp tại `ket-qua/session.md`. Nhóm còn cần đọc guideline v0 và kiểm thử 2 frame trước khi sửa vòng 1.

**Cập nhật phân công:** đã sửa TEAM vòng 2 để đổi chỗ K1/K2, tạo hai lịch và lưu `ket-qua/session.md`. Danh sách tự chọn dùng SEED 42, đã có `local/frames.txt` và `local/frames_L1.txt` đến `frames_L5.txt`.

**Nếu đang làm một mình:** làm bài [nhập môn bằng ảnh](docs/lab/nhap-mon-day-24.html) và điền [phiếu cá nhân](ngay-24/phieu-ca-nhan.md) trước (25–35 phút). Bài này chỉ thay bài nhóm khi coach thông báo; không tạo bí danh giả để đủ ba người kiểm.

## CP00 — Chuẩn bị đầu vào

- [x] Có nhóm 5 người và mã nhóm Nhom42 trong `TEAM.md`.
- [x] Có dữ liệu VF đã giải nén: `C:\Users\linhc\Downloads\Data-VF\Data-VF`, 60 BIN mỗi sequence_01…05.
- [x] Người dùng xác nhận được tự chọn: đã chọn 30 frame khác nhau từ Data-VF bằng SEED 42, chia 6 frame/người; xem `ket-qua/session.md`.
- [x] Người dùng xác nhận được tự chọn frame khó. Đã chốt 5 frame ưu tiên kiểm theo tiêu chí ít điểm LiDAR trong 50 m nhất mỗi phần việc: `s04f23`, `s04f38`, `s04f46`, `s05f42`, `s05f07`. Số đo tại `ket-qua/frame_difficulty.csv`; đây là tiêu chí sàng lọc của nhóm, chưa phải kết luận lỗi nhãn/che khuất.
- [x] Người dùng xác nhận hạn nộp “12h đêm nay”: **00:00 ngày 11/12/2026, giờ Việt Nam (UTC+7)**. Hoàn tất gửi trước 23:59 ngày 10/12/2026 để tránh sát hạn.
- [x] GitHub API xác nhận origin `44244432664/K5-L2-Day24-HaiDang-CuboidChain` là fork Public.
- [x] Người dùng xác nhận fork HaiDang là repo chung và đã đủ 5 thành viên. Nguồn xác nhận: người dùng; không phải API danh sách collaborator.
- [x] Có mã nguồn CVAT ở `D:\Github\cvat` (compose mặc định v2.83.0), repo Day 14 có `vf_cvat.py` và `pp_prelabel.py`; người dùng cung cấp tài khoản `linhcao`.
- [x] Docker và CVAT đã chạy, API `/api/server/about` trả phiên bản 2.83.0.
- [x] Người dùng xác nhận đã đăng nhập CVAT; có môi trường Day 14 chạy được CLI pre-label. Chọn nhánh tạo task ở CP03; chưa có task ID, chưa chạy suy luận hoặc xác nhận API task bằng SDK.

**Kết quả rà soát bổ sung CP00:**

- Danh sách 30 frame và SEED 42 do nhóm tự chọn theo quyền người dùng xác nhận; không dùng danh sách Day 14 thay cho Day 24.
- API GitHub liệt kê collaborator trả HTTP 401 khi chưa xác thực; thông tin đủ 5 thành viên được chốt theo xác nhận của người dùng.
- Môi trường `.venv` trong repo Day 14 chạy được `scripts/pp_prelabel.py --help`; chưa kiểm chạy suy luận trên frame được giao.
- SDK trong môi trường Day 14 đang là **2.84.0**, khác server **2.83.0**. Trước khi dùng `vf_cvat.py` ở CP03 cần dùng SDK 2.83.x; môi trường Day 24 đã có đúng 2.83.0. Chưa thay thư viện của repo Day 14.

**Trạng thái CP00: hoàn tất chuẩn bị.** Bước tiếp theo: CP01 kiểm API task bằng SDK; CP03 tạo task/pre-label và ghi ID thật. Khi kiểm trên CVAT, xác minh độ khó thực tế của 5 frame đã sàng lọc, ghi bằng chứng trước QC5; số điểm ít không tự chứng minh vật bị che hoặc hộp sai.

**Xong khi:** có đầu vào thật để chia phần việc. Chưa có dữ liệu/frame/SEED thì cần nhận từ coach, không tự điền kết quả giả.

## CP01 — Kiểm tra môi trường

```powershell
Set-Location 'D:\Github\K5-L2-Day24-HaiDang-CuboidChain'
python --version
Start-Process 'http://localhost:8080/api/server/about'
```

- [x] Docker Desktop và CVAT local đã chạy. API `http://localhost:8080/api/server/about` trả `2.83.0`; container dùng `cvat/server:v2.83.0`.
- [x] Đã tạo `.venv` riêng bằng Python 3.11. Dùng lệnh gọi trực tiếp dưới đây, không cần kích hoạt PowerShell.
- [x] Đã cài requirements và `cvat-sdk==2.83.0` trên Python 3.11.9. `pip check` báo không có dependency lỗi.
- [x] Đã chạy `check_setup.py --data-vf "C:\Users\linhc\Downloads\Data-VF\Data-VF"`: starter và cấu trúc dữ liệu đạt. Đây chưa phải kiểm tra đăng nhập CVAT.

Các lệnh dùng cho máy này (SDK 2.83.0 theo cấu hình compose hiện có; phải đối chiếu lại API khi server chạy):

```powershell
.\.venv\Scripts\python.exe -X utf8 -m pip install -r requirements.txt "cvat-sdk==2.83.0"
.\.venv\Scripts\python.exe -X utf8 -c "from importlib.metadata import version; print(version('cvat-sdk'))"
.\.venv\Scripts\python.exe -X utf8 check_setup.py --cvat-url http://localhost:8080 --cvat-user linhcao --data-vf "C:\Users\linhc\Downloads\Data-VF\Data-VF"
```

Nhập mật khẩu trực tiếp trong terminal khi được hỏi, không lưu vào hồ sơ. Dùng `-X utf8` vì pip trong môi trường này gặp lỗi đọc tiếng Việt trong requirements nếu thiếu tùy chọn đó. Trong các CP sau, dùng đường dẫn Data-VF hai cấp ở trên.

Sau khi mở Docker Desktop và engine sẵn sàng, khởi động bản CVAT phù hợp (không dùng `cvat-day2`, compose ở đó mặc định 2.74.1):

```powershell
Set-Location 'D:\Github\cvat'
docker compose up -d
Set-Location 'D:\Github\K5-L2-Day24-HaiDang-CuboidChain'
```

- [x] `check_setup.py` với đủ tham số CVAT và data báo **Sẵn sàng**; đăng nhập và API task hoạt động, CVAT/SDK cùng 2.83.0.
- [x] Đã đọc hướng dẫn `docs/lab-day24.html` để chuẩn bị guideline và quy trình; bạn có thể mở bằng `Start-Process .\docs\lab-day24.html`.

**Xong khi:** đọc được dữ liệu, đăng nhập được CVAT và API task hoạt động.

## CP02 — T1: Chia phần việc và lập hồ sơ

```powershell
New-Item -ItemType Directory -Force local, ket-qua, ket-qua/snapshots | Out-Null
```

- [x] Đã tạo `local/frames.txt`: 30 mã khác nhau, 6 mỗi người, theo quyền tự chọn đã xác nhận; SEED 42.
- [x] Đã chạy `session.py` với 5 mã học viên theo TEAM; có `schedule.csv` và `schedule_r2.csv`, kiểm đúng frame và đổi K1/K2.

```powershell
python scripts/session.py local/frames.txt TA TB TC --out ket-qua/schedule.csv
```

- [x] Đã tạo `ket-qua/session.md`: mã nhóm, SEED nhóm chọn, SHA256, thành viên và phân vai. Task ID bổ sung sau khi tạo ở CP03.
- [x] Đã điền `TEAM.md` và chép vào `ket-qua/TEAM.md`.
- [x] Đã phân trách nhiệm: guideline — Cao Quang Linh; audit — Nguyễn Tuấn Hưng; script — Đặng Minh Quân; QC5 — Nguyễn Hải Đăng.

**Xong khi:** mỗi L có 6 frame và ba vai T/K1/K2 rõ ràng. `session.py` không nhận tham số SEED; ghi SEED trong hồ sơ.

## CP03 — T2: Guideline v0, task và pre-label gốc

- [x] Đã viết `ket-qua/guideline_v0.md` với 8 Rule ID, tiêu chí và nguồn đối chiếu; cần nhóm đọc và kiểm thử trước vòng 1.
- [x] Bao phủ: che khuất, thưa điểm, hướng đầu, đáy chạm đường, ranh giới Car/Truck.
- [x] Bản v0 dùng đúng 5 lớp Car, Truck, Bus, Pedestrian, Cyclist và E1–E8; không thêm mã riêng.
- [x] Đã kiểm đúng 6 frame mỗi L, đúng 5 lớp và cuboid **Shape**; tải và đọc thành công đủ 210 ảnh camera qua API CVAT (7 ảnh/frame). ID hộp và số hộp trên CVAT khớp snapshot r0.

**Nếu coach đã chuẩn bị task và pre-label đúng:** xuất thẳng r0, không nạp lại.

**Nếu chưa có task/pre-label:** làm tại repo Day 14 theo [sổ tay lệnh](ngay-24/lab-24.md). Tạo `frames_L1.txt` từ đúng 6 frame L1 trong lịch, rồi chạy bằng môi trường Day 14:

```powershell
python scripts/vf_cvat.py prelabel --student DAY24-NHOM03-L1 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --out local/pp_L1.json
```

Đổi tên nhóm/L1 cho đúng. Lệnh tạo task chưa tạo nhãn PointPillars. Chép JSON đầu ra vào `local/pp_L1.json` của **Day 24**, quay lại repo Day 24 rồi chạy (123 là task ID ví dụ):

```powershell
python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task 123
```

Chỉ push vào task trống. Kiểm tra mọi cảnh báo hộp bị bỏ qua.

```powershell
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task 123 --out ket-qua/snapshots/r0_L1.csv
```

- [x] Đã tạo đủ task 57–61 cho L1–L5 và xuất `r0_L1.csv`…`r0_L5.csv`; số hộp tương ứng 194, 208, 163, 150, 185 (tổng 900), upload bỏ qua 0 hộp.
- [ ] Bước thực hành của nhóm trước vòng 1: đọc guideline v0, kiểm thử 2 frame trong CVAT và ghi nhận điểm mơ hồ. Chưa đánh dấu thay cho nhóm.

**Rà soát kỹ thuật r0 chuẩn bị kiểm thử 2 frame (2026-12-10 10:30 UTC+7):**
- CVAT `2.83.0` đang chạy tại `http://localhost:8080`; `TEAM.md` khớp `ket-qua/TEAM.md` và `schedule_r2.csv` (đang ở trạng thái modified cục bộ, chưa commit).
- Trên toàn bộ `r0_L1..L5` (900 hộp), PointPillars chỉ sinh 3 lớp `Car`/`Cyclist`/`Pedestrian`, **0 hộp `Truck` và 0 hộp `Bus`** — cần rà kỹ xe bán tải, xe tải, xe buýt để sửa lớp (`E4`) hoặc thêm hộp (`E5`).
- Trên `r0_L1.csv` (194 hộp, task `57` / job `60`): chạy thử read-only `scripts/checks_starter.py` ghi nhận **74 cờ** (`local/r0_L1_starter_flags.csv`), ảnh BEV/cạnh hỗ trợ lưu cục bộ tại `local/pilot_bev_L1/` (ngoài `ket-qua/`).
- Đã chạy pipeline kiểm chéo AI/Model cục bộ (**YOLO11s-seg 2D + chiếu 3D LiDAR + kiểm đáy kép**) trên đủ `210` ảnh camera / `30` frame (`local/yolo_2d_all.json`, `local/ai_verify_L1..L5/`, `local/ai_curated_L1..L5.json`, `local/ai_review_L1_L5.md`). Kết quả rà soát trước khi sửa:
  - `L1` (Task 57): đề xuất xóa `44` hộp ma `E6` (ego + bụi cây/cây/xe đỗ), cập nhật `19` hộp (`E4/E2`), thêm `13` vật sót `E5` (kèm `27` mục soi trực tiếp trên CVAT). Riêng 2 frame pilot (`s01f52`, `s03f33`) là `21` xóa / `8` sửa / `2` thêm.
  - `L2`–`L5` (Task 58–61): đề xuất lần lượt `L2 (55/12/4)`, `L3 (25/14/2)`, `L4 (29/18/7)`, `L5 (48/21/6)` (xóa/sửa/thêm `E5`).
  - Có sẵn công cụ áp dụng lên CVAT theo lượt không đè `r0`: `local/ai_apply_cvat.py` (mới kiểm `--dry-run`, chưa ghi vào CVAT).
- Đã phát hiện bẫy `E2` trên vỉa hè/làn xe đạp nâng cao (vd `s01f52 cam07/cam08`): không hạ theo `R_DAY` 4 m vì dễ làm hộp chìm xuống dưới nền vỉa hè.

**Xong khi:** có guideline v0 và `r0_L<n>.csv` cho mọi phần việc.

## CP04 — T3: Kiểm chéo vòng 1

- [x] Chép mẫu `templates/audit_log_r1.csv` thành `ket-qua/audit_log_r1.csv` (đã ghi `431` dòng audit thật cho `luot=2,3`, khớp lịch và snapshot).
- [x] T sửa nhãn (với AI/Model được Coach cho phép + rà soát ảnh ghép): xóa hộp ma, thêm vật thiếu (`E5`), sửa lớp/đáy (`E4`/`E2`). Đã cập nhật CVAT task `57`–`61` và xuất `r1_L1_T.csv`…`r1_L5_T.csv` (`163, 157, 140, 128, 143` cuboid).
- [x] K1 kiểm và sửa hình học/cụm điểm LiDAR/che khuất (`E3`/`E7`/`E8`/`E1`), cập nhật CVAT, ghi `413` dòng `luot=2` vào `ket-qua/audit_log_r1.csv` và xuất `r1_L1_K1.csv`…`r1_L5_K1.csv`.
- [x] K2 kiểm tiếp bằng đối chiếu `YOLOWorld` 2nd-opinion/kích thước/hướng, cập nhật CVAT, ghi `18` dòng `luot=3` và xuất `r1_L1_K2.csv`…`r1_L5_K2.csv` (`163, 157, 140, 128, 143`; tổng `731` cuboid).
- [x] Audit ghi đúng frame, ID của bản trước lượt kiểm, mã lỗi, mức, bằng chứng và phương pháp kiểm chứng AI/hình học; không chuyển task sang máy khác, giữ nguyên `r0_L1..L5.csv`.

Dùng lại lệnh `export_snapshot.py` ở CP03 và đổi `--out` đúng lượt. Xuất ngay sau khi lưu, trước khi bàn giao. Mỗi L cần **4 snapshot** tính cả r0.

```powershell
python -m labkit --checkpoint round-1
python scripts/prelabel.py cost ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv
```

- [x] Lặp phép đo cost cho cả 5 phần `L1`–`L5` (`r0` -> `r1_*_K2`): `L1 cost=52.3 (tiet_kiem=0.679)`, `L2 cost=39.9 (0.746)`, `L3 cost=23.0 (0.836)`, `L4 cost=33.9 (0.735)`, `L5 cost=42.1 (0.706)`. Đã chạy `labkit --checkpoint round-1` (đạt) và `cp4_turn.py check-audit` (đạt `431` dòng).

**Xong khi:** kiểm tra round-1 đạt, mọi L qua đủ lượt, audit có bằng chứng. (Ghi chú: một số ca biên còn lại như hộp gần thân xe `#6933` ở `s04f38` hay bụi cây/xe buýt ngắn ở `s03f33` được chuyển sang xử lý ở `CP05` `checks.py` và vòng 2 `CP06`).

## CP05 — T4: Viết ít nhất 6 luật kiểm lỗi

- [x] Chép `scripts/checks_starter.py` thành `ket-qua/checks.py`.
- [x] Giữ 3 luật mẫu về đáy/kích thước/số điểm và thêm ít nhất 3 hàm `rule_*` dựa trên lỗi thực tế.
- [ ] Hoàn tất minh họa từng luật mới, gồm kiểm cờ nhầm bằng đúng snapshot. Đã có 3 ví dụ khớp audit và test tổng hợp; chưa xác minh đủ mọi ví dụ thực tế. Ca tự tạo ghi riêng, không trộn số đo dữ liệu thật.

```powershell
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

- [x] Viết `ket-qua/script_report.md`: luật, recall/precision, tử số/mẫu số, kết quả theo mã lỗi và theo luật, ví dụ cờ đúng/nhầm.
- [x] Giữ `null` nếu không có mẫu số và giải thích lý do. Cờ chưa khớp audit chưa chắc là cờ nhầm; xem lại đúng snapshot trước khi kết luận.
- [x] Đo trên `_T` và `_K1` bằng công cụ trên, không lấy bản `_K2` đã sửa lỗi để đo khả năng phát hiện lỗi vòng 1.

**Rà soát kỹ thuật CP05 (2026-12-10, giờ UTC+7):**
- `ket-qua/checks.py` hiện có 7 luật: `R_DAY`, `R_SIZE`, `R_PTS`, `R_DUPLICATE`, `R_AXIS`, `R_CENTER`, `R_GROUND_ONLY`. Ghi chú OVERLAP/CLASS_SHAPE của bản khác không mô tả code hiện tại.
- Trên 10 snapshot r1 `_T`/`_K1`: 431 audit so được, 1.273 cờ, 76 khớp; **recall = 76/431 = 0,176**, **precision tối thiểu = 76/1.273 = 0,060**. Docker tính lại cho kết quả trùng.
- E7 recall 67/70, precision 67/920; E3 precision 8/8; E1 recall 1/16; E8 recall 0/248; E4 recall 0/2; E2/E6 không có dòng audit nên recall `null`. Xem JSON và báo cáo hiện tại, không dùng số cũ 74/965.
- Giới hạn đã ghi rõ trong `script_report.md`: E1 là đảo đầu 180° nên footprint đối xứng không phân biệt được đầu/sau; E8 là che khuất theo góc nhìn camera, nhiều vật che ở xa BEV; E4 cần bằng chứng camera. Cờ chưa khớp audit được mở bằng `bev_viz.py` (ảnh BEV chỉ giữ `local/`, không nộp).
- Môi trường chạy: Python 3.10.6 + numpy 1.26.4 (chỉ cần numpy cho checks/eval). 4 lỗi `test_check_setup.py` là kiểm tra phiên bản Python 3.11, có sẵn từ trước, không liên quan đến luật kiểm.

**Xong khi:** script chạy hết vòng 1, đủ ≥6 luật, có báo cáo và minh họa. Lệnh BEV để kiểm cờ có trong [sổ tay](ngay-24/lab-24.md); ảnh BEV chỉ giữ local.

## CP06 — T5: Điểm yếu, mục tiêu và guideline v1

```powershell
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
```

- [ ] Viết `ket-qua/member_report_v0.md`: mỗi người một điểm yếu có số, một hành động và mục tiêu vòng 2 chốt trước khi làm.
- [x] Có `ket-qua/cr_form.csv` với 3 đề xuất và bằng chứng; trạng thái đều chờ duyệt.
- [ ] Coach duyệt ít nhất 1 đề xuất; ghi người duyệt/trạng thái thật.
- [x] Có `ket-qua/guideline_v1.md` giữ nguyên v0, ghi 0 thay đổi được duyệt. Không áp dụng CR chờ duyệt. Người dùng xác nhận coach xét sau nộp; tiêu chí coach duyệt ≥1 vẫn chưa đạt.
- [x] Có lịch vòng 2 giữ frame/tác giả và đổi K1/K2:

```powershell
python scripts/session.py local/frames.txt TA TB TC --round 2 --out ket-qua/schedule_r2.csv
```

**Xong khi:** có mục tiêu đo được, guideline v1 và lịch đổi K1/K2; ghi thay đổi vào session/TEAM.

## CP07 — T6: Vòng 2 và cổng QC

- [x] Bắt đầu từ K2 vòng 1, dùng guideline v1 giữ nguyên v0 và lịch vòng 2 trên task phục hồi 41–45.
- [x] Có `audit_log_r2.csv`, ghi một E5 Bus được AI thêm ở K1 L4; không ghi giả lỗi hoặc xác nhận của người.
- [x] Đã lưu/xuất đủ 15 snapshot T → K1 → K2 của lượt AI trên mọi L. Kiểm độc lập bằng người và phân xử hình học vẫn chờ; không đánh đồng lưu 3 phiên bản với kiểm xong nhãn bằng 4 view.
- [ ] Trước mỗi lần bàn giao: chạy `checks.py` trên snapshot vừa lưu; sửa cờ hoặc ghi lý do giữ lại. Nếu sửa tiếp, xuất lại snapshot cuối của lượt đó và kiểm lại.
- [x] Có `qc_gate_r2.csv` ghi số cờ cho 15 snapshot và trạng thái chờ phân xử, audit có `co_bi_script_co`. Chưa có lỗi/nhận xét mới do người kiểm xác nhận.

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
python scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
```

- [x] Có `member_report_v1.md` với số hộp trước/sau; mức đạt mục tiêu để null vì kiểm hình học chưa đủ so sánh. Không suy ra cải thiện 100% từ audit không có E3.
- [ ] Tính tỷ lệ đạt mục tiêu = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), giới hạn 0…1; xem [rubric](RUBRIC.md).

**Xong khi:** mọi L đủ 7 snapshot tính cả hai vòng và r0; bản v1 là tập K2 vòng 2.

## CP08 — T7: QC5 và quyết định lô

- [x] Khóa tên file, hash và mốc commit `34f45ec` của bộ `r2_L<n>_K2.csv`, lịch và guideline v1 trên nhánh `dang` trước lượt người xác nhận QC5. Mẫu hiện tại là kế hoạch kiểm, chưa giả nhận kiểm trước mốc commit.
- [x] Có hai CSV QC5 với metadata và trạng thái chờ; chưa ký đạt hộp hoặc quét E5 đầy đủ.
- [x] Đã lấy ngẫu nhiên trong từng nhóm từ r2 K2, seed 42: 60 hộp duy nhất, 12/L, đủ frame khó nhóm được phép tự chọn, Truck/Bus và dải >30–50 m; nội dung mẫu còn chờ kiểm.
- [ ] Chốt trước và quét ≥1 frame mỗi L để tìm vật thiếu, ưu tiên cả frame thưa/không có hộp; ghi bằng chứng vào `qc5-frames.csv`.
- [ ] Nếu không đủ hộp/hạn ngạch, ghi rõ và trao đổi coach; không nhân bản dòng để đủ 60.
- [x] Có memo `decision.md`: Hold do 60 mẫu và 5 frame còn chờ xác minh. Chưa ký nghiệm thu và chưa nhập một lượt kiểm hoàn tất vào HTML.

Quyết định theo đúng thứ tự ở mục 8.5 của lab:

1. Phạm vi/phiên bản lô chưa xác minh → **Hold**.
2. Lỗi nặng trong mẫu hoặc E5 nặng đã xác minh khi quét → **Rework**.
3. Số liệu mâu thuẫn, ngoài phạm vi hoặc thiếu thông tin bắt buộc → **Hold**.
4. Thiếu hạn ngạch cuboid → **Hold**.
5. Lỗi chính >5% cuboid đã kiểm → **Rework**.
6. Chưa quét đủ danh sách hoặc còn ca chờ phân xử → **Hold**.
7. Còn lại → **Release**.

E5 ở ≤30 m là lỗi nặng; E5 ở >30–50 m là lỗi chính, báo riêng theo frame. Với mẫu đủ và các điều kiện khác đạt: 3/60 lỗi chính đạt ngưỡng, 4/60 thì Rework.

```powershell
python -m labkit --checkpoint qc
```

**Xong khi:** hai bảng QC và memo khớp cùng bản v1; quyết định có số liệu và căn cứ.

## CP09 — T8–T9: Gold, 5 slide và exit ticket

- [ ] Coach so Gold trên chính bộ v1 dùng ở QC5; ghi số coach công bố vào `ket-qua/gold_report.md` và giải thích kết quả. Không tự điền số khi chưa được công bố.
- [x] Có `ket-qua/present.pdf` đủ 5 trang, đã render và kiểm bố cục; nêu rõ Hold, Gold chưa có và kết quả AI:
  1. Gói frame/pre-label: accept/edit/delete/missed trên một L.
  2. Dây chuyền, phân vai, sơ đồ chuyển lượt.
  3. Điểm yếu → hành động → số trước/sau vòng 2.
  4. Luật kiểm, recall/precision, luật bắt tốt nhất.
  5. Quyết định lô và bài học từ Gold.
- [x] PDF có số liệu cho từng mục và ghi null/chưa đo khi thiếu dữ liệu; chỉ chứa văn bản/số liệu, không có ảnh camera/CVAT/BEV. Đã kiểm PDF 5 trang và không có ảnh nhúng.
- [ ] Mỗi người làm exit ticket 3 câu ở mục 12 của lab theo cách coach thu bài.

**Xong khi:** có báo cáo Gold, PDF đủ 5 slide và đã làm bài cá nhân cuối buổi.

## CP10 — Kiểm tra đủ hồ sơ và nộp

Danh sách bắt buộc trong `ket-qua/`:

| Nhóm | Tệp |
| --- | --- |
| Nhóm và lịch | `TEAM.md`, `session.md`, `schedule.csv`, `schedule_r2.csv` |
| Quy tắc | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` |
| Nhật ký | `audit_log_r1.csv`, `audit_log_r2.csv` |
| Snapshot, mỗi L | `snapshots/r0_L<n>.csv`, `r1_L<n>_T.csv`, `r1_L<n>_K1.csv`, `r1_L<n>_K2.csv`, `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv` — tất cả trong `snapshots/` |
| Script và cải thiện | `checks.py`, `script_report.md`, `member_report_v0.md`, `member_report_v1.md` |
| QC5 | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |
| Cuối buổi | `gold_report.md`, `present.pdf` |

```powershell
python -m labkit --checkpoint submit
git status --short
git add -- ket-qua/ CP.md
git diff --cached --name-only
```

- [x] `labkit` round-1/qc/submit đạt; đã kiểm tính nhất quán hồ sơ bàn giao Hold, hash và hạn ngạch mẫu. Chất lượng nhãn còn ca chờ, không coi checker là chứng nhận QC.
- [x] Đã kiểm 80 tệp công bố: hồ sơ nhóm, CP, mã hỗ trợ và test; không có BIN/PCD/camera/BEV/Gold gốc hoặc thông tin đăng nhập; bản riêng ở `local/`. Sáu file guide đang sửa được giữ ngoài commit.
- [x] Đã commit `34f45ec` và push đúng `origin/dang`; không push `main`. Lệnh thực tế dùng refspec `HEAD:refs/heads/dang`, không dùng push ngầm định:

```powershell
git commit -m "Complete Day 24 CuboidChain submission"
git push
```

- [x] Đã kiểm tương đương truy cập công khai bằng HTTPS không đăng nhập: repo Public, CP/HANDOVER/decision/PDF trên nhánh `dang` đọc được và SHA256 khớp local. Không tuyên bố đã mở cửa sổ ẩn danh. Hash `main` remote sau push vẫn là `d08b61238586a466520a8d42bfd6028e4c1f2827`, đúng giá trị trước thao tác.
- [ ] Mỗi thành viên nộp URL trang chính fork lên LMS trước hạn.

**Hoàn thành khi:** hồ sơ thật đã lên fork Public và từng người đã nộp link.

## Tài liệu để đối chiếu

- [README](README.md): tổng quan và setup.
- [Lab HTML](docs/lab-day24.html): yêu cầu chi tiết, mã lỗi, quy tắc QC5.
- [Sổ tay lệnh](ngay-24/lab-24.md): thao tác CLI theo chặng.
- [CHECKPOINTS](CHECKPOINTS.md), [SUBMISSION](SUBMISSION.md): mốc và tệp cần nộp.
- [RUBRIC](RUBRIC.md): thang điểm; [RULES](RULES.md): quy định dữ liệu/quy trình.
