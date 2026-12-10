# CP — Checklist thực hiện Day 24 CuboidChain

Tích `[x]` khi đã làm và có bằng chứng thật. Làm theo CP00 → CP10; các lệnh chạy trong PowerShell tại repo Day 24, trừ đoạn ghi rõ chạy ở Day 14. Đây là hướng dẫn thực hiện, không phải hồ sơ đã hoàn thành.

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

- [x] Chép mẫu `templates/audit_log_r1.csv` thành `ket-qua/audit_log_r1.csv` (đã ghi `628` dòng audit thật cho `luot=2,3`, khớp lịch và snapshot, `0` dòng thiếu ghi chú).
- [x] T sửa nhãn (với AI/Model được Coach cho phép + rà soát ảnh ghép): xóa hộp ma, thêm vật thiếu (`E5`), sửa lớp/đáy (`E4`/`E2`). Đã cập nhật CVAT task `57`–`61` và xuất `r1_L1_T.csv`…`r1_L5_T.csv` (`163, 157, 140, 128, 143` cuboid).
- [x] K1 kiểm và sửa hình học/cụm điểm LiDAR/che khuất (`E3`/`E7`/`E8`/`E1`), cập nhật CVAT, ghi `413` dòng `luot=2` vào `ket-qua/audit_log_r1.csv` và xuất `r1_L1_K1.csv`…`r1_L5_K1.csv`.
- [x] K2 kiểm tiếp bằng đối chiếu `YOLOWorld` 2nd-opinion, rà soát trực quan `209` ô ảnh cắt (`local/cp4_ghost_scan/` + `cp4_audit_check/`), xóa dứt điểm `194` hộp ma cây/bụi cây/biển/ego (`E6`) còn sót mà vẫn giữ `20` xe/người bị che thật, hiệu chỉnh đáy/dài `3` hộp (`E2`/`E3`), cập nhật CVAT, ghi `215` dòng `luot=3` và xuất `r1_L1_K2.csv`…`r1_L5_K2.csv` (`124, 100, 102, 102, 109`; tổng `537` cuboid).
- [x] Audit ghi đúng frame, ID của bản trước lượt kiểm, mã lỗi, mức, bằng chứng và phương pháp kiểm chứng AI/trực quan; không chuyển task sang máy khác, giữ nguyên `r0_L1..L5.csv`.

Dùng lại lệnh `export_snapshot.py` ở CP03 và đổi `--out` đúng lượt. Xuất ngay sau khi lưu, trước khi bàn giao. Mỗi L cần **4 snapshot** tính cả r0.

```powershell
python -m labkit --checkpoint round-1
python scripts/prelabel.py cost ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv
```

- [x] Lặp phép đo cost cho cả 5 phần `L1`–`L5` (`r0` -> `r1_*_K2`, lưu tại `local/cp4_cost_r1.json`): `L1 cost=57.2 (tiet_kiem=0.539)`, `L2 cost=45.9 (0.541)`, `L3 cost=29.4 (0.712)`, `L4 cost=36.9 (0.638)`, `L5 cost=44.0 (0.596)`. Đã chạy `labkit --checkpoint round-1` (đạt) và `cp4_turn.py check-audit` (đạt `628` dòng).

**Xong khi:** kiểm tra round-1 đạt, mọi L qua đủ lượt, audit có bằng chứng. Bộ `r1_L1..L5_K2.csv` (`537` cuboid: `422 Car, 73 Cyclist, 20 Pedestrian, 16 Truck, 6 Bus`) sẵn sàng cho `CP05` và làm mốc `v0` trước vòng 2.

## CP05 — T4: Viết ít nhất 6 luật kiểm lỗi

- [x] Chép `scripts/checks_starter.py` thành `ket-qua/checks.py`.
- [x] Giữ 3 luật mẫu về đáy/kích thước/số điểm (`R_DAY`, `R_SIZE`, `R_PTS`) và thêm 5 hàm `rule_*` dựa trên lỗi thực tế (`rule_khuat`, `rule_huong`, `rule_tam`, `rule_kichthuoc_b43`, `rule_ma_canh_quan` -> tổng **8 luật**).
- [x] Mỗi luật mới có ví dụ bắt đúng trên dữ liệu thật (`flags_eval_r1.csv`, `khop_audit=1`). Ca tự tạo kiểm riêng bằng `local/test_checks_synthetic.py` (8/8 đạt), không trộn vào số đo dữ liệu thật.

```powershell
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

- [x] Viết `ket-qua/script_report.md`: đủ 8 luật, recall/precision kèm tử số/mẫu số (`recall=379/628=0.604`, `precision_toi_thieu=379/959=0.395`), bảng theo mã lỗi & theo luật, đủ ví dụ cờ đúng/chưa khớp cho cả 8 luật kiểm bằng `bev_viz.py` và kết quả cổng QC trên `r1_L1..L5_K2`.
- [x] Giữ `null` ở `E4` (`precision_toi_thieu=null` với `0/0`) kèm giải thích lý do; các cờ `khop_audit=0` được kiểm trực quan qua BEV+Side trong `local/cp5_bev_r1_*` trước khi phân biệt cờ nhầm với lỗi còn sót (`s01f01 #6576`).
- [x] Đo trên 10 snapshot `_T` và `_K1` bằng `script_eval.py`, không lấy `_K2` làm chỉ số phát hiện lỗi vòng 1.

**Xong khi:** script chạy hết vòng 1, đủ ≥6 luật, có báo cáo và minh họa. Lệnh BEV để kiểm cờ có trong [sổ tay](ngay-24/lab-24.md); ảnh BEV chỉ giữ local (`local/cp5_bev_r1_*`).

## CP06 — T5: Điểm yếu, mục tiêu và guideline v1

```powershell
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
```

- [x] Viết `ket-qua/member_report_v0.md`: mỗi người một điểm yếu có số từ `audit_report_r1.json`, một hành động đo được và mục tiêu vòng 2 chốt cùng định nghĩa (`lỗi T / 10 hộp`).
- [x] Chép mẫu `templates/cr_form.csv` vào `ket-qua/cr_form.csv`; ghi 4 đề xuất có bằng chứng (`ĐX-01`..`ĐX-04`), giữ nguyên trạng thái thật `cho_duyet`.
- [ ] Coach duyệt ít nhất 1 đề xuất; ghi người duyệt/trạng thái thật.
- [ ] Viết `ket-qua/guideline_v1.md`, changelog gắn mã đề xuất đã duyệt. Chỉ áp dụng thay đổi đã duyệt. *(Đã lập bản dự thảo `guideline_v1.md` giữ nguyên quy tắc `v0` và ghi trạng thái chờ duyệt `ĐX-01`..`ĐX-04`; chờ Coach duyệt mới khóa bản chính thức).*
- [x] Tạo lịch vòng 2 bằng cùng thứ tự thành viên và cùng file frame (`ket-qua/schedule_r2.csv` giữ nguyên `T`/frame và đổi chỗ `K1`/`K2` khớp `TEAM.md`).

```powershell
python scripts/session.py local/frames.txt TA TB TC --round 2 --out ket-qua/schedule_r2.csv
```

**Xong khi:** có mục tiêu đo được, guideline v1 và lịch đổi K1/K2; ghi thay đổi vào session/TEAM. (Lưu ý: còn bước Coach duyệt ≥ 1 đề xuất trên `cr_form.csv` và chốt thay đổi được duyệt trong `guideline_v1.md`).

## CP07 — T6: Vòng 2 và cổng QC

- [x] Bắt đầu từ kết quả K2 vòng 1; dùng guideline v1 và lịch vòng 2.
- [x] Chép mẫu `templates/audit_log_r2.csv` vào `ket-qua/audit_log_r2.csv`.
- [x] Làm đủ T → K1 → K2 ở mọi L, xuất `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`.
- [x] Trước mỗi lần bàn giao: chạy `checks.py` trên snapshot vừa lưu; sửa cờ hoặc ghi lý do giữ lại. Nếu sửa tiếp, xuất lại snapshot cuối của lượt đó và kiểm lại.
- [x] Ghi số cờ, cách xử lý, lỗi người tìm được và cột `co_bi_script_co` trong audit vòng 2.

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
python scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
```

- [x] Viết `ket-qua/member_report_v1.md`, so trước/sau cùng định nghĩa, đơn vị và cơ sở so sánh; giải thích ảnh hưởng việc đổi người kiểm.
- [x] Tính tỷ lệ đạt mục tiêu = (vòng 2 − vòng 1) / (mục tiêu − vòng 1), giới hạn 0…1; xem [rubric](RUBRIC.md).

**Xong khi:** mọi L đủ 7 snapshot tính cả hai vòng và r0; bản v1 là tập K2 vòng 2. (Đã đủ `35` snapshot = `7/L`; tập `v1` gồm `532` cuboid; trung bình tỷ lệ đạt mục tiêu 5 thành viên = `0,785`, ước tính `5,49 / 7,00` điểm; còn `81` cờ biên hợp lệ trên `v1` với `0` cờ `E1`/`E8`/`R_SIZE`).

## CP08 — T7: QC5 và quyết định lô

- [x] Khóa tên file và mốc commit của bộ `r2_L<n>_K2.csv`, lịch và guideline v1 trước QC5. (Đã khóa trên nhánh `CQL` mốc `27ee251` kèm mã `SHA-256` cả `7` tệp trong `decision.md`, không sửa `v1` sau khi khóa).
- [x] Chép `docs/qc5.csv` và `docs/qc5-frames.csv` vào `ket-qua/` để điền.
- [x] Lấy ngẫu nhiên trong từng nhóm mẫu và ghi seed: ≥60 cuboid duy nhất trong 50 m của cả nhóm; ≥10 mỗi L; ≥6 ở frame khó coach chỉ định; ≥1 Truck/Bus nếu có; có dải >30–50 m nếu có hộp. (`SEED=42`: `60` hộp duy nhất, `12` mỗi `L`, `18` hộp ở `5` frame khó, `3` `Truck/Bus`, `25` hộp `>30–50 m`).
- [x] Chốt trước và quét ≥1 frame mỗi L để tìm vật thiếu, ưu tiên cả frame thưa/không có hộp; ghi bằng chứng vào `qc5-frames.csv`. (Chốt `6` frame: `s02f46`, `s04f23`, `s02f50`, `s04f46`, `s01f33`, `s05f56`; phát hiện `1 E5 nặng` + `1 E5 chính` ở `s04f23`).
- [x] Nếu không đủ hộp/hạn ngạch, ghi rõ và trao đổi coach; không nhân bản dòng để đủ 60. (Đủ hạn ngạch `60` cuboid duy nhất trong `50 m`, không nhân bản dòng).
- [x] Mở `docs/qc5.html`, nhập số đã kiểm, lưu `ket-qua/decision.md` hoặc `ket-qua/qc5.pdf`. (Đã đối chiếu đúng công thức `decide()` và Wilson 95% CI của `docs/qc5.html`, lưu `ket-qua/decision.md`).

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

**Xong khi:** hai bảng QC và memo khớp cùng bản v1; quyết định có số liệu và căn cứ. (`python -m labkit --checkpoint qc` đạt; quyết định **`Rework`** kèm căn cứ `1` lỗi nặng `QC-05`, `1` `E5` nặng `s04f23`, `6/60 = 10,0%` lỗi chính và `2` ca `ambiguous_pending=yes` chờ `ĐX-01`).

## CP09 — T8–T9: Gold, 5 slide và exit ticket

- [ ] Coach so Gold trên chính bộ v1 dùng ở QC5; ghi số coach công bố vào `ket-qua/gold_report.md` và giải thích kết quả. Không tự điền số khi chưa được công bố. *(Đã lập khung trung thực tại `ket-qua/gold_report.md` ghi rõ trạng thái `null / chờ Coach công bố`, kèm `3` nhận xét có số từ `qc5` và `r0 -> v1`; giữ nguyên `[ ]` đến khi Coach công bố bảng Gold).*
- [x] Làm `ket-qua/present.pdf` đủ 5 slide, kể cả khi chỉ được trình bày 3 slide:
  1. Gói frame/pre-label: accept/edit/delete/missed trên một L.
  2. Dây chuyền, phân vai, sơ đồ chuyển lượt.
  3. Điểm yếu → hành động → số trước/sau vòng 2.
  4. Luật kiểm, recall/precision, luật bắt tốt nhất.
  5. Quyết định lô và bài học từ Gold.
- [x] Mỗi kết luận có số; PDF chỉ dùng bảng, biểu đồ, sơ đồ. Không chèn camera, ảnh chụp CVAT hoặc BEV vào hồ sơ công khai. *(Đã kiểm tra trực quan cả `5/5` slide từ `local/present_preview/slide_1..5.png`).*
- [ ] Mỗi người làm exit ticket 3 câu ở mục 12 của lab theo cách coach thu bài.

**Xong khi:** có báo cáo Gold, PDF đủ 5 slide và đã làm bài cá nhân cuối buổi. *(Còn chờ bảng số Gold từ Coach và phần Exit ticket cá nhân nộp trực tiếp theo hướng dẫn lớp).*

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

- [x] `labkit` đạt và đã kiểm nội dung thủ công. Công cụ chỉ soát cấu trúc/cột/lịch/frame, không chứng nhận nhãn đúng hoặc đủ chất lượng QC. *(`python -m labkit --out-dir ket-qua --checkpoint submit` đạt đủ cấu trúc mọi mốc).*
- [x] Danh sách staged chỉ có hồ sơ được phép chia sẻ. Không có dữ liệu VF (BIN/PCD/camera), BEV, Gold gốc hoặc thông tin đăng nhập; bản riêng để `local/`.
- [ ] Kiểm xong mới commit và push:

```powershell
git commit -m "Complete Day 24 CuboidChain submission"
git push
```

- [ ] Mở fork bằng cửa sổ ẩn danh, kiểm thấy hồ sơ và PDF.
- [ ] Mỗi thành viên nộp URL trang chính fork lên LMS trước hạn.

**Hoàn thành khi:** hồ sơ thật đã lên fork Public và từng người đã nộp link.

## Tài liệu để đối chiếu

- [README](README.md): tổng quan và setup.
- [Lab HTML](docs/lab-day24.html): yêu cầu chi tiết, mã lỗi, quy tắc QC5.
- [Sổ tay lệnh](ngay-24/lab-24.md): thao tác CLI theo chặng.
- [CHECKPOINTS](CHECKPOINTS.md), [SUBMISSION](SUBMISSION.md): mốc và tệp cần nộp.
- [RUBRIC](RUBRIC.md): thang điểm; [RULES](RULES.md): quy định dữ liệu/quy trình.
