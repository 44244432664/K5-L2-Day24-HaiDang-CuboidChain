# Quản lý hoàn thành Day 24 cho nhóm 5 người

Cập nhật ngày 10/12/2026, UTC+7. Đây là điểm vào duy nhất để quản lý việc còn lại, kết quả tự động và phản hồi người kiểm. Đầu vào là nhãn đã làm ở vòng 1; không chạy lại PointPillars, không dựng lại lịch sử và không dùng Gold để sửa nhãn.

## Cập nhật mới nhất sau khôi phục CVAT và lượt công cụ kỹ thuật vòng 2

Phần này thay thế các trạng thái lịch sử "chưa có r2/CVAT chưa chạy" ở bên dưới. Task gốc 57–61 không tồn tại trên máy này; đã tạo task **41–45** từ cùng dữ liệu/frame/r1 K2, không đổi 20 snapshot cũ. `task_migration.csv` ánh xạ đủ 731 ID. Task mới giữ trên cùng máy phục hồi trong các lượt công cụ kỹ thuật.

- Đã xuất **15 snapshot r2 thật** qua API, ghi 15 cổng script và một audit E5 Bus ở K1 L4. Tổng nhãn 731 → 732, trong phạm vi ngang 50 m: 731 hộp. Bus kế thừa hình học Day13, được đối chiếu ảnh chiếu cam05/cam09 và bằng chứng bus 0,750; đặt occluded theo vật cản thấy trên camera. Cần người kiểm lại hình học, không coi hình chiếu/công cụ kỹ thuật là chứng nhận chuẩn.
- Đã chạy **phân tích camera trong Docker trên 210 ảnh camera**, kết quả cho 400 ứng viên: 150 hỗ trợ lớp hiện tại, 24 xung đột lớp, 16 hỗn hợp, 210 không có phát hiện ảnh ghép. `camera_second_opinion.csv` có bằng chứng từng ca; không tự xóa/relabel các ca công cụ kỹ thuật bất đồng.
- **`human_final_review.csv`: 127 hộp duy nhất** cần người ưu tiên (P0, ca xung đột/hỗn hợp và đủ 60 mẫu QC5), cộng 5 frame quét E5. Đây là danh sách kiểm cuối gộp, không biến 273 ca còn lại thành nhãn được người xác nhận. Nếu mẫu phát hiện lỗi hệ thống phải mở rộng kiểm. Có ID server mới và link task, không phải tìm theo ID máy cũ.
- `guideline_v1.md` giữ nguyên nội dung quy tắc v0; 3 CR vẫn chờ. Người dùng xác nhận coach chỉ xét sau nộp; không ghi coach đã duyệt. Không tự áp dụng đơn A/B.
- Mẫu QC5 đã rút từ chính 5 r2 K2, khóa hash trong `v1_freeze_manifest.json`, seed 42, 12/L. 60 mẫu còn chờ hình học/hướng/che khuất, 5 frame chờ xác minh độ phủ E5. Memo **Hold**; chưa ký nghiệm thu.
- `member_report_v1.md` có số hộp thật; mức đạt mục tiêu E3 để null vì chưa đủ lượt kiểm so sánh. `script_eval_r2.json`: 1.259 cờ, audit so được 0, E5 ngoài mẫu 1, recall null; precision tối thiểu 0 không phải kết luận tất cả cờ sai.
- `gold_report.md` ghi đúng thông tin người dùng: coach không cung cấp Gold; số Gold null. [Đáp án exit ticket tham khảo](exit_ticket_reference.md) là gợi ý ôn tập, chưa được Coach xác nhận và không thay bài cá nhân.
- Đã tạo và render kiểm `present.pdf` đủ **5 trang**, chỉ bảng/văn bản/số liệu, không có ảnh VF. `labkit --checkpoint qc` và `submit` đều đạt cấu trúc; các điều kiện nội dung còn chờ như trên.

**Việc người làm tối thiểu sau công cụ kỹ thuật:** kiểm 127 hộp trong bảng gộp và 5 frame, phản hồi theo ID server; mỗi người xác nhận mục tiêu và 3 câu exit ticket; coach xem CR sau nộp như người dùng xác nhận. Không có số Gold thì giữ null. Chưa thể gọi lab đạt Release hay hoàn thành toàn bộ CP nội dung chỉ vì checker đủ file.

**Công bố Git:** sau yêu cầu mới của người dùng, đã commit/push bộ hồ sơ riêng nhánh `dang`, commit khóa v1 `34f45ec`. Đã kiểm ref remote và xác nhận `main` giữ nguyên `d08b61238586a466520a8d42bfd6028e4c1f2827` trước/sau thao tác. HTTPS không đăng nhập xác nhận repo Public, CP/HANDOVER/decision/PDF đọc được và hash khớp. Bộ hồ sơ giữ trạng thái Hold, không giả nhận nghiệm thu hoặc nộp LMS. Sáu file guide đang sửa vẫn ở local ngoài commit. Các điều kiện nội dung còn chờ được ghi trong CP và HANDOVER.

**Trạng thái hiện tại: chưa hoàn tất vòng 2/QC5. Chưa có căn cứ Release.** Cổng sửa đáy tự động chưa chọn được ca nào; bản nháp L4 được thêm một hộp Bus tham chiếu Day13 để kiểm lại, còn các nháp khác giữ nhãn r1 K2. Không coi bản nháp là kết quả vòng 2 đã nghiệm thu.

## Việc đã xác minh trên máy này

| Nội dung | Kết quả |
| --- | --- |
| Phạm vi | 5 phần việc, 6 frame/phần, 30 frame; lịch vòng 2 đã đổi K1/K2 đúng |
| r0 | 900 hộp; giữ nguyên 5 snapshot gốc |
| r1 K2 | 731 hộp; 730 hộp có tâm trong bán kính ngang 50 m; L1 có 1 hộp ngoài phạm vi |
| Dấu vết vòng 1 | Đủ 20 snapshot; `labkit --checkpoint round-1` đạt |
| Audit | 431 dòng: 413 lượt K1, 18 lượt K2; 0 lỗi nối vai/ID/biến đổi trường đã ghi sửa theo bộ kiểm bổ sung |
| Mã lỗi audit | E8=248, E3=95, E7=70, E1=16, E4=2 |
| Nguồn audit | PL=390, T=41; đây là phân loại của hồ sơ vòng 1, không phải quan sát lại lịch sử |
| Data-VF | 30/30 frame khớp số điểm tổng, 0–30 m và 30–50 m với `frame_difficulty.csv`; kiểm số điểm dùng XYZ như manifest, phạm vi nhãn dùng XY |
| Bộ script nhóm | 7 luật: DAY, SIZE, PTS, DUPLICATE, AXIS, CENTER, GROUND_ONLY |
| Đo script | 76/431 recall = 17,6%; 76/1.273 precision tối thiểu ≈6,0%, trên 10 snapshot T/K1 trước sửa |
| Kiểm r1 K2 hiện tại | 629 cờ luật, 612 hộp cần quy trình sàng lọc lọc; đây không phải 612 lỗi đã xác minh |
| Mức ưu tiên | P0=41, P1=226, P2=345; không giao người ngồi kiểm thủ công toàn bộ bảng này |
| Hình hỗ trợ | Đã dựng 30 ảnh BEV và 30 bảng ảnh camera, đủ 210 ảnh camera đúng timestamp; chỉ lưu local |
| Day 13 | 3 frame chung, 18 hộp tham chiếu: 14 ghép cùng lớp, 3 khác lớp, 1 chưa ghép; nhãn học viên, không phải Gold |
| CVAT | `localhost:8080` từ chối kết nối khi kiểm; chưa thể áp dụng nhãn hoặc xuất snapshot vòng 2 trên server |
| Runtime | Python hiện có 3.10.11, NumPy có sẵn, chưa có CVAT SDK trong Python này; guide yêu cầu Python ≥3.11 và SDK khớp CVAT |

Kiểm audit bổ sung xác nhận các trường liên quan đã thay đổi sau lượt ghi sửa; không chứng minh thay đổi đó đúng hình học hoặc đúng lớp. Đối chiếu số điểm là kiểm khớp manifest, không phải kiểm byte toàn bộ dataset.

## Phần việc còn lại và điều kiện hoàn thành

| Thứ tự | Việc còn lại | công cụ kỹ thuật làm trước | Người/coach làm phần cuối | Bằng chứng hoàn thành |
| --- | --- | --- | --- | --- |
| 1 | T4 sprint script | Đã tạo 7 luật, chạy đúng phiên bản, báo cáo số thật; tiếp tục sàng cờ dư | Xem các minh họa và phản hồi ca báo nhầm | `checks.py`, `script_report.md`, số đo và ví dụ có căn cứ |
| 2 | T5 điểm yếu | Đã tổng hợp nguồn lỗi, đề xuất hành động và mục tiêu trước vòng 2 | Mỗi người xác nhận/chỉnh một hành động | `member_report_v0.md`, mục tiêu chốt trước r2 |
| 3 | T5 thay đổi guideline | Đã tạo ≥3 CR chờ duyệt và bản v1 nháp giữ v0 | Coach duyệt ≥1 CR, cho biết đơn A/B nếu có | `cr_form.csv`, `guideline_v1.md` có changelog CR đã duyệt |
| 4 | T6 vòng 2 | quy trình sàng lọc xem cả 30 frame, kiểm nhãn, phát hiện vùng chưa có hộp; sửa bản nháp rồi kiểm độc lập lần 2 | Kiểm các ca công cụ kỹ thuật bất đồng; K1/K2 chịu trách nhiệm theo lịch | 15 snapshot r2 T/K1/K2 xuất sau lưu thật, audit r2, log cổng QC |
| 5 | T7 QC5 | Khóa/hash r2 K2; rút mẫu phân tầng, tự điền metadata và kết quả công cụ kỹ thuật | Kiểm chứng mẫu, ca E5 và ca mơ hồ; QA ký | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |
| 6 | T8 Gold | Tạo bảng tiếp nhận, tính nhận xét sau khi có số coach | Coach so Gold trên đúng v1 đã khóa | `gold_report.md` với 3 nhận xét có số thật |
| 7 | T9 trình bày | Sinh 5 slide từ số đã xác minh | Nhóm kiểm nội dung; từng người làm exit ticket | `present.pdf` đủ 5 slide, exit ticket do coach thu |
| 8 | Bàn giao | Chạy checker, so tệp public, so fork public | Chỉ thực hiện commit/push/LMS theo yêu cầu riêng | `labkit --checkpoint submit` và đối chiếu nội dung guide |

Chưa có: `audit_log_r2.csv`, 15 snapshot r2, guideline v1 đã duyệt, báo cáo thành viên sau r2, hai CSV QC5 đã kiểm, quyết định lô, Gold report và PDF cuối. Không tạo tệp giả để checker báo đủ.

## Quy trình tự động trước, người kiểm sau

1. **Khóa đầu vào.** Dùng r1 K2 làm nền. Giữ r0/r1 bất biến, lưu SHA256, task/frame/ID và guideline áp dụng. Hai bộ Data-VF đã đối chiếu manifest; đường dẫn chạy tiếp ưu tiên đường dẫn người dùng chỉ định bên dưới.
2. **quy trình sàng lọc toàn bộ bằng chứng.** Gom 612 ứng viên thành 30 gói frame. quy trình sàng lọc xem camera và LiDAR trước, đối chiếu nhãn Day13 ở 3 frame chung, tự ghi `keep / proposed_edit / pending` cho từng ứng viên. Các cờ CENTER/PCA đơn lẻ phải được quy trình sàng lọc lại, không biến thành 345 nhiệm vụ tay.
3. **Sửa nhãn nháp có dấu vết.** Mỗi thay đổi phải có ID, trường trước/sau, bằng chứng và guideline. Tự sửa lỗi số học chắc chắn; fit đáy/tâm/kích thước chỉ khi cụm điểm và camera ủng hộ. E1 cần dấu hiệu đầu/đuôi; E4 cần đặc điểm vật; E8 cần view xác nhận; ít điểm không đủ để xóa. Không ép kích thước về dải chuẩn để chỉ hết cờ.
4. **công cụ kỹ thuật kiểm độc lập.** Kiểm lại bằng view/phép đo khác; nếu dùng lại cùng heuristic thì ghi là tự kiểm, không gọi độc lập. Bất đồng, E5 gần và nguy cơ ngược đầu chuyển P0. Lưu trace công cụ kỹ thuật riêng, không gán hành động công cụ kỹ thuật thành quan sát của cá nhân.
5. **Người chỉ xử lý phần còn lại.** Xem ca P0 còn bất đồng, mẫu QC5 và một mẫu kiểm chéo các quyết định công cụ kỹ thuật giữ nguyên. Phản hồi theo cú pháp ngắn bên dưới; sửa tay phần khó nếu kéo/căn bằng CVAT nhanh hơn mô tả. Một lỗi hệ thống phát hiện trong mẫu phải mở rộng sang cả nhóm lỗi/frame liên quan.
6. **Lưu vòng 2 thật.** Trên máy có CVAT, so trạng thái server với baseline trước khi áp dụng; backup annotation; cập nhật theo ID, không xóa/nạp lại toàn task. Xuất snapshot sau từng lượt T/K1/K2, ghi audit với ID ở phiên bản trước lượt đó và người chịu trách nhiệm theo lịch r2. Chạy cổng QC trước khi chuyền, ghi cả cờ giữ lại và lý do.
7. **Nghiệm thu.** Chốt v1 rồi mới rút mẫu chính thức. Mẫu thử hiện tại không thay thế QC5. Sau chỉnh nhãn ở giai đoạn QC, tăng phiên bản và kiểm lại phạm vi bị ảnh hưởng; không sửa âm thầm bộ đã ký.

**Không giao cả 612 ứng viên cho người.** Đích thiết kế là công cụ kỹ thuật hoàn tất sàng lọc và sửa nháp trước, người kiểm 12 mẫu QC/phần việc cộng các ngoại lệ còn lại. Đây là mục tiêu giảm công sức, không phải số phút hay tỷ lệ tự động hóa đã đo đạt.

## Phân công vòng 2 và trách nhiệm 5 người

| Thành viên | T | K1 | K2 | Người chỉ cần chốt thêm |
| --- | --- | --- | --- | --- |
| Cao Quang Linh · 03050 | L1 | L4 | L5 | Guideline, CR và bằng chứng cho ca E8 mơ hồ |
| Đặng Quốc Thái · 03166 | L2 | L5 | L1 | Rà ca lớp/hướng và chuẩn bị lời trình bày |
| Đặng Minh Quân · 03171 | L3 | L1 | L2 | Kết quả luật, cờ đúng/cờ nhầm, mục tiêu cải thiện |
| Nguyễn Hải Đăng · 03190 | L4 | L2 | L3 | QC5, các ca Day13 khác lớp/thiếu Bus và quyết định |
| Nguyễn Tuấn Hưng · 03199 | L5 | L3 | L4 | Hash/snapshot/audit và gom kết quả thành hồ sơ |

Ba lượt vẫn nối tiếp T → K1 → K2 cho mỗi L. Trong mỗi lượt, năm người có thể xử lý song song; không kiểm phần của mình. công cụ kỹ thuật hỗ trợ toàn bộ phần chuẩn bị, không ký thay năm người. Giữ mã học viên đầy đủ theo `TEAM.md`/CSV khi ghi audit.

Ngân sách đề xuất sau khi công cụ kỹ thuật đã sàng xong: 5 phút cả nhóm xem ví dụ/CR; 15–25 phút mỗi người cho các ngoại lệ và mẫu được giao; 5–10 phút chốt audit/mục tiêu, cộng thời gian coach/exit ticket. Nếu công cụ kỹ thuật không phân xử được nhiều ca thì phải mở rộng thời gian kiểm, không bỏ quota. Các con số này là ước lượng kế hoạch.

## Ca cần ưu tiên trước khi sửa hàng loạt

| Ca | Phát hiện | Hành động công cụ kỹ thuật tiếp theo | Người xác nhận |
| --- | --- | --- | --- |
| Hệ thống E8 | 248 dòng vòng 1; nhiều bằng chứng dựa che theo tia phương vị | So camera/view, giữ riêng ca không xác định; không coi phần trăm bị che theo tia là ground truth | Linh, cùng K1/K2 theo lịch |
| `s05f42`, tham chiếu Day13 idx3 Bus | Chưa ghép được với r1 K2; tâm (3,531;20,466), khoảng ngang 20,77 m; hộp tham chiếu có 931 điểm nhưng có thể gồm nền | công cụ kỹ thuật đã xem bảng 7 camera và BEV: có bus phía sau xe con; cần định vị chiếu/căn cụm để xác nhận đúng đối tượng trước thêm hộp; ứng viên E5 gần, chưa kết luận lỗi đã xác minh | Đăng/Hưng |
| `s03f11 #7199` | Day13 Car, r1 Truck, BEV-IoU 0,744 | Camera phân biệt chở người/chở hàng; không lấy nhãn cũ làm đáp án | Đăng/Linh |
| `s05f42 #7276, #7274` | Day13 Car, r1 Truck, IoU 0,657/0,612 | So camera; ít nhất một phương tiện dạng van, cần xem cấu trúc khoang và công dụng | Đăng/Hưng |
| `s04f38 #6933` | Session ghi ca sát thân xe còn biên | Mở ảnh/cụm đúng ID; chưa xác nhận lại hình học trong phiên này | Thái/Đăng/Quân |
| `s01f52 #7471` | 50,18 m, ngoài phạm vi ngang 50 m | Ghi ngoài phạm vi, không tính vào mẫu/denominator; không xóa tự động vì nhận đơn A chưa có xác nhận | Linh/Quân/Thái |
| Vùng chưa có hộp | Luật duyệt box không phát hiện đầy đủ E5 | Quét toàn cảnh 30 frame, ưu tiên 5 frame khó và ca Bus trên | K1/K2 được giao |

Nhận xét từ ảnh trong phiên này mới chỉ áp dụng ca `s05f42`; chưa tuyên bố công cụ kỹ thuật đã xem bằng mắt hết 30 gói ảnh.

## QC5 và phần không thể thay bằng placeholder

- Sau khi khóa r2 K2, lấy **≥60 hộp duy nhất**, **≥10/L**, **≥6 ở frame khó**, có Truck/Bus và dải >30–50 m nếu có; random trong từng tầng và lưu seed. Kế hoạch hiện tại: 12/L, seed 42.
- Mẫu thử từ r1 hiện có 60 hộp, 13 hộp frame khó; giữ ở local, chưa ai đánh dấu đạt/sai. Phải lấy lại trên chính v1 đã khóa.
- Chốt ≥1 frame/L để quét E5; `frame_scan_plan.csv` đã lên lịch cả 30 frame, 5 frame khó là tối thiểu ưu tiên. Chưa frame nào được ghi `scanned` chỉ vì đã dựng ảnh.
- Lỗi nặng xác minh trong phạm vi hoặc E5 nặng ≤30 m → Rework. Thiếu phạm vi/bằng chứng/quota hoặc còn phân xử → Hold. Đủ điều kiện, không lỗi nặng, lỗi chính ≤5% và quét đủ mới Release. Đếm mỗi hộp theo mức nặng nhất.
- Gold chỉ nhập số coach công bố sau khi v1 khóa. Không dùng bảng A Day13 làm Gold. Exit ticket của từng người vẫn do coach thu/chấm.
- Đơn A/B chưa có bằng chứng được giao. Không tự thu phạm vi xuống 30 m hoặc tách Cyclist. CR chờ duyệt giữ quy tắc v0 tương ứng; ≥1 CR vẫn cần coach duyệt theo guide mục 7/T5.

## Tệp và lệnh dùng tiếp

| Tệp | Dùng để làm gì |
| --- | --- |
| [review_queue.csv](review_queue.csv) | Danh sách đầy đủ cho quy trình sàng lọc theo frame, mã RV ổn định trên baseline hiện tại |
| [flags_current.csv](flags_current.csv) | Cờ trên đúng r1 K2 hiện tại, chưa phải lỗi thật |
| [draft_changes.csv](draft_changes.csv) | Trước/sau của sửa nháp; hiện 0 dòng sửa vì chưa đạt cổng |
| [automation_manifest.json](automation_manifest.json) | Hash 20 snapshot, counts, kết quả kiểm audit/dữ liệu, trạng thái thật |
| [reference_day13_comparison.csv](reference_day13_comparison.csv) | Đối chiếu nhãn học viên Day13 ở ba frame chung |
| [script_report.md](script_report.md) | Số đo script, giới hạn và cách kiểm ví dụ |
| [member_report_v0.md](member_report_v0.md) | Điểm yếu và mục tiêu vòng 2 đề xuất trước khi chạy |
| [cr_form.csv](cr_form.csv), [guideline_v1_draft.md](guideline_v1_draft.md) | ≥3 đề xuất chờ coach; chưa áp dụng |
| `../local/automation/review.html` | 30 gói ảnh camera/BEV và bảng ca từng frame; mở bằng trình duyệt local |
| `../local/automation/candidates/draft_L*.csv` | Bản nháp nhãn, L4 thêm Bus từ Day13 với ID tạm, chưa upload, không dùng thay r2 chính thức |
| `../local/automation/projected/` | 30 ảnh ghép chiếu cuboid lên camera theo calibration Day14; có thể bị che hoặc chồng nét, cần đối chiếu |
| `../local/automation/proposed_day13_bus.csv` | Nguồn, bằng chứng và trạng thái nháp Bus; cần kiểm khớp đúng xe, hướng và kích thước |
| `../local/automation/qc_sample_preview.csv` | Mẫu thử phân tầng từ r1, không dùng nghiệm thu cuối |
| `../local/automation/human_feedback.csv` | Có thể ghi phản hồi người; chạy lại script không ghi đè tệp này |

Chạy từ gốc repo; dùng `-X utf8` để tránh lỗi tiếng Việt trên PowerShell. Các script không đăng nhập hoặc sửa CVAT.

```powershell
python -X utf8 scripts/prepare_review.py --data-vf 'I:\downloads\vinuni AA\day13\Data-VF\Data-VF' --reference-day13 'I:\downloads\vinuni AA\K5-L23-Day13-NguyenHaiDang-2A202603190-PointCloud-Cuboid-Lab\submission\D13-2A202603190-bangA.csv'
python -X utf8 scripts/render_review.py --data-vf 'I:\downloads\vinuni AA\day13\Data-VF\Data-VF'
python -X utf8 scripts/render_projected.py --data-vf 'I:\downloads\vinuni AA\day13\Data-VF\Data-VF'
python -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf 'I:\downloads\vinuni AA\day13\Data-VF\Data-VF' --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
$env:PYTHONUTF8='1'
python -m unittest discover -s tests -p test_team_automation.py
python -X utf8 -m labkit --checkpoint round-1
```

Đầu ra của hai script chuẩn bị là tệp sinh lại được; ghi phản hồi vào phần cuối file tổng hoặc `human_feedback.csv`, không sửa trực tiếp bảng generated rồi chạy lại. Công cụ hiện chưa tự đọc/áp dụng phản hồi người vào nhãn; bước thực thi phản hồi vẫn do công cụ kỹ thuật tiếp nhận và kiểm chứng. Sau r2 chạy `script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv` trên đúng audit r2 và snapshot r2, rồi `labkit --checkpoint qc`/`submit`.

## Nhật ký quản lý

| Mốc | Thao tác | Kết quả |
| --- | --- | --- |
| 10/12 · Kiểm repo | Đọc README/RULES/SUBMISSION/RUBRIC/CHECKPOINTS, guide HTML, lệnh lab, hồ sơ và công cụ | Vòng 1 đủ hình thức; còn T4–T9 và exit ticket |
| 10/12 · Tái kiểm | So Data-VF manifest 30 frame, audit 431 dòng, hash 20 snapshot | Khớp; không sửa r0/r1 |
| 10/12 · Script | Tạo 7 luật, chạy 10 snapshot trước kiểm, đo recall/precision | 76/431 và 76/1.273; cần quy trình sàng lọc cờ trước người |
| 10/12 · Chuẩn bị review | Gom queue, draft, QC preview, frame plan và 30 bộ ảnh | Sẵn sàng công cụ kỹ thuật/người kiểm; 0 chỉnh nhãn đạt cổng tự động |
| 10/12 · Tham chiếu | So Bảng A Day13 | 3 khác lớp, 1 ứng viên Bus cần định vị; chưa kết luận E5 thật |
| 10/12 · Giới hạn hiện tại | Kiểm CVAT API | Không có dịch vụ ở cổng 8080; chưa lưu nhãn r2 |
| 10/12 · Bổ sung ảnh | Chiếu 731 hộp r1 lên ảnh của 30 frame với calibration, công cụ Day14 | Có ảnh chiếu trong local; thấy hình chiếu không chứng minh hộp khớp vật |
| 10/12 · Nháp Bus | Camera s05f42 cho thấy bus phía sau xe con; thêm cuboid Day13 idx3 vào nháp L4, ID tạm | Ảnh `projected_draft/L4_s05f42.jpg` chiếu hộp vàng lên vùng bus ở cam05/cam09; vẫn cần kiểm chính xác cạnh, đáy, hướng và che khuất trước khi áp dụng CVAT |
| 10/12 · Kiểm công cụ | 4 test mới đạt trên Python 3.10; 11 test công cụ gốc đạt với `PYTHONUTF8=1`; toàn suite trên Python 3.12 môi trường Day14 chạy 19 test, 18 đạt và 1 bỏ qua do thiếu matplotlib | Test BEV bị bỏ qua ở 3.12 đã chạy đạt trong bộ 11 test bằng Python 3.10 có matplotlib; không cài/thay thư viện môi trường Day14 |

Lần thử toàn suite đầu bằng Python hệ thống lỗi thiếu CVAT SDK và encoding của subprocess; chạy lại bằng các môi trường sẵn có và bật `PYTHONUTF8=1` đã cho kết quả trên. Chưa kiểm tích hợp ghi CVAT do server chưa chạy. Chưa commit, push hoặc nộp LMS trong lượt chuẩn bị này.

## Phản hồi người và quyết định áp dụng

Ghi ngắn: `RV-xxxx | giữ/sửa/chờ | camera/view + dấu hiệu | trường cần sửa | người kiểm`. Có thể phản hồi cả frame hoặc nhóm lỗi khi quy tắc chung đã rõ. Nếu chỉnh tay, ghi ID trước/sau và thao tác để gom vào audit thật.

Chưa có phản hồi trong phiên tái kiểm này. Khi có phản hồi, công cụ kỹ thuật cập nhật kết quả, xử lý nhãn và nối lại cổng QC; chỉ đóng mục khi có artifact kiểm chứng tương ứng.

## Sàng lọc lần 2 và QC sơ bộ bằng Docker

- **400 ca được chọn** trong `qc_candidates_400.csv`: 399 từ 612 ứng viên ban đầu và một ca Bus tham chiếu không có ID hộp hiện tại. Danh sách bao phủ đủ 30 frame, gồm cả 41 ca P0 ban đầu, 3 ca khác lớp với Day13 và ứng viên Bus. Mọi cờ E1, E2, E6 và E8 đang có đều được giữ.
- **213 ca tạm hoãn** trong `qc_candidates_deferred.csv` đều chỉ có cờ E7 từ median điểm. Đây là thứ tự ưu tiên dựa trên luật và độ phủ, không phải kết luận 213 hộp đúng. Nếu mẫu E7 phát hiện lỗi hệ thống, phải kiểm thêm nhóm tạm hoãn; việc chọn này không thay phép lấy mẫu QC5 ngẫu nhiên sau khóa v1.
- Mỗi phần việc được giao cho K1 theo `schedule_r2.csv`, K2 là người kiểm tiếp theo; không ai kiểm phần mình là tác giả. Mỗi tệp cá nhân lọc từ danh sách tổng, trạng thái đều là chờ kiểm; chưa ghi thay người thực hiện.

| K1 | Phần | Số ca | Tệp |
| --- | --- | ---: | --- |
| Cao Quang Linh · 2A202603050 | L4 | 80 | `qc_candidates_2A202603050.csv` |
| Đặng Quốc Thái · 2A202603166 | L5 | 80 | `qc_candidates_2A202603166.csv` |
| Đặng Minh Quân · 2A202603171 | L1 | 79 | `qc_candidates_2A202603171.csv` |
| Nguyễn Hải Đăng · 2A202603190 | L2 | 81 | `qc_candidates_2A202603190.csv` |
| Nguyễn Tuấn Hưng · 2A202603199 | L3 | 80 | `qc_candidates_2A202603199.csv` |

Quy tắc có thể tái lập bằng `python -X utf8 scripts/select_qc.py`. Chọn theo P0, bất đồng Day13, các tín hiệu ngoài E7, frame khó, lớp ít gặp và khoảng cách; dùng SHA-256 với seed 42 để phá hòa. Phân bổ 79/81 nhằm giữ tín hiệu E8 ở L2 thay vì loại để cân bằng tuyệt đối. Mỗi lần chạy chỉ tạo lại 2 CSV tổng; sau đó cần tạo lại các CSV cá nhân nếu danh sách thay đổi. Lựa chọn theo rủi ro không thể dùng làm ước lượng tỷ lệ lỗi ngẫu nhiên của lô.

Docker CVAT 2.84.0 đã chạy; container `cvat/server:v2.84.0` được chạy độc lập không có mạng, gắn repo và Data-VF chỉ đọc và ghi kết quả vào `local/automation/docker/`. Đã tính lại 10 snapshot trước kiểm: 431 audit, 1.273 cờ, 76 khớp; JSON **trùng hoàn toàn** lần tính local. Đã chạy 7 luật trên 5 snapshot K2: lần lượt L1=132, L2=130, L3=128, L4=118, L5=121 cờ, tổng 629; đa tập kết quả trùng `flags_current.csv`. Đây là QC bằng heuristic chứ chưa phải kiểm xác nhận 400 ca, quét E5 đầy đủ hay QC5 chính thức. Chưa thay nhãn CVAT, xuất snapshot r2 hoặc ký thay người kiểm.
