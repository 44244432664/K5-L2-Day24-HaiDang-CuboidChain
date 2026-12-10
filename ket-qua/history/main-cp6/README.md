# Lưu bản main trước khi merge dang

Nguồn: commit `d89e8fca67891874784f2adbcf9f56c2537d97cb` của `main`, cũng là mốc `back_up` khi merge ngày 10/12/2026. Nhánh `dang` được merge từ `acd93c76946a385a9e6a154d937998ee0da19403`. Merge giữ lịch sử của cả hai nhánh.

Bảy file dưới đây xung đột add/add. Bản chính trong `ket-qua/` dùng bộ đã đi cùng vòng 2 và bàn giao của `dang`; bản CP5/CP6 của `main` được giữ nguyên từng byte tại đây. `manifest.json` ghi đường dẫn nguồn và SHA256 để kiểm tra.

| File lưu | Cách giải quyết |
| --- | --- |
| [checks.py](checks.py) | Giữ bản dang làm script chính: các script vòng 2 và test dùng R_DUPLICATE/R_GROUND_ONLY. Giữ các luật R_OVERLAP/R_CLASS_SHAPE của main trong bản lịch sử; không trộn luật rồi dùng lại số đo cũ. |
| [flags_eval_r1.csv](flags_eval_r1.csv) | Giữ 965 cờ của bộ main tại đây; bản chính đi cùng checks.py của dang có 1.273 cờ. |
| [script_eval_r1.json](script_eval_r1.json) | Giữ số đo main 74/431, 74/965; bản chính dùng số đo dang 76/431, 76/1.273. |
| [script_report.md](script_report.md) | Lưu nguyên báo cáo main cùng phiên bản luật/số đo tương ứng; báo cáo chính giữ nội dung dang có vòng 2. |
| [cr_form.csv](cr_form.csv) | Giữ đủ 4 CR của main; bản chính có 3 CR của dang. Các ID CR-01/02/03 là ID trong từng phiên bản, không đồng nhất đề nghị giữa hai bản. Cả hai bộ vẫn chờ duyệt, không tự áp dụng hay đánh dấu đã duyệt khi merge. |
| [guideline_v1.md](guideline_v1.md) | Giữ nguyên guideline và 4 đề nghị main; bản chính giữ v0 dùng cho vòng 2 của dang, chưa áp dụng CR. Guideline chính giữ nguyên byte để hash khóa v1 còn hợp lệ. |
| [member_report_v0.md](member_report_v0.md) | Giữ đầy đủ mục tiêu và nhận xét CP06 main; bản chính dùng định nghĩa nguồn T và mẫu số của dang để khớp báo cáo vòng 2. Không cộng hai bộ chỉ số hoặc coi là cam kết thành viên. |

`ket-qua/flags.csv` được main thêm riêng và vẫn giữ nguyên tại vị trí cũ; đây là kết quả CP5/CP6, không phải đầu ra mới của script chính. Các đường dẫn tương đối trong các file lưu trữ được giữ nguyên theo bản gốc. Muốn tái chạy bộ cũ, dùng checkout riêng tại commit nguồn, không chạy bản checks.py bên trong thư mục lịch sử.

Các thay đổi riêng của main, gồm `TEAM.md`, `audit_report_r1.json`, `flags.csv` và phiếu cá nhân Cao Quang Linh, được giữ nguyên. Các file riêng của dang, snapshot vòng 2 và hash khóa v1 được giữ nguyên. Không đưa sáu file hướng dẫn đang sửa ở local vào merge. HOLD và các việc chờ người kiểm/coach trong hồ sơ không thay đổi do merge Git.
