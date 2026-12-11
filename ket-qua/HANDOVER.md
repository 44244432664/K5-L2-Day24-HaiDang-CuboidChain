# Bàn giao Day24 trên nhánh dang

## Trạng thái giao lô

**HOLD**, chưa có người ký nghiệm thu. Bộ v1 gồm 5 snapshot `r2_L<n>_K2.csv`, 732 hộp toàn bộ và 731 hộp trong phạm vi ngang 50 m. Quyết định và số liệu tại [decision.md](decision.md). Không suy ra Release từ việc checker đủ cấu trúc.

## CP08 đến CP10

| CP | Kết quả được bàn giao | Điều kiện còn thiếu |
| --- | --- | --- |
| CP08 | Hash khóa v1; mẫu ngẫu nhiên phân tầng 60 hộp, seed 42, 12/L và 13 hộp frame khó; hai CSV và memo Hold | 60 mẫu chưa xác nhận đầy đủ hình học/hướng/che khuất; 5 lượt quét E5 còn chờ xác minh. Không tính tỷ lệ lỗi bằng 0 khi còn thiếu kiểm. |
| CP09 | PDF 5 trang đã render kiểm; báo cáo Gold chưa được cung cấp; đáp án exit ticket là đề xuất cần xác nhận | Coach không cung cấp Gold theo người dùng xác nhận. Không có bằng chứng 5 thành viên đã nộp exit ticket; không ký thay cá nhân. |
| CP10 | Bộ hồ sơ và mã hỗ trợ đã công bố riêng nhánh `dang`; commit khóa v1 `34f45ec`; checker round-1/qc/submit đạt cấu trúc; HTTP không đăng nhập xác nhận hồ sơ và PDF công khai, hash khớp | Việc nộp LMS của từng thành viên chưa được thực hiện trong phiên này. |

Coach xét CR sau khi nộp theo người dùng xác nhận. Cả ba CR vẫn chờ duyệt; guideline v1 giữ nguyên nội dung v0, không áp dụng CR hoặc đơn A/B chưa được giao. Các điều kiện chưa đạt vẫn để mở trong [CP.md](../CP.md), không tích xong chỉ vì có tệp.

## Phần người kiểm cuối

Mở [human_final_review.csv](human_final_review.csv): **127 hộp duy nhất**, gộp ca P0, ca công cụ kỹ thuật bất đồng/hỗn hợp và toàn bộ 60 mẫu QC5, cộng 5 frame quét E5 trong [qc5-frames.csv](qc5-frames.csv). Bảng có task và ID server thật trên máy hiện tại. Phân công theo lịch K1/K2, không tự kiểm phần do mình làm tác giả. Nếu mẫu cho thấy lỗi hệ thống, mở rộng kiểm sang nhóm liên quan thay vì coi các hộp chưa xem là đúng.

## Bằng chứng tự động

- Task gốc 57–61 thuộc máy trước, không tồn tại trên server này. Đã khôi phục đúng dữ liệu/nhãn lên task 41–45, giữ ánh xạ 731 ID trong [task_migration.csv](task_migration.csv).
- Đã xuất đủ 15 snapshot vòng 2 từ API; thêm một Bus ở K1 L4 sau đối chiếu nhãn học viên Day13, camera được hiệu chuẩn và phát hiện ảnh phân tích camera. Lượt thực hiện ghi nguồn quy trình ghi hồ sơ trong audit; không giả nhận người đã thực hiện.
- Công cụ phục hồi chạy trong Docker đủ 210 ảnh camera: 150/400 ca hỗ trợ lớp hiện tại, 24 xung đột, 16 hỗn hợp, 210 không ghép phát hiện ảnh. Không ghép được không đồng nghĩa hộp ma; hỗ trợ lớp không chứng minh hình học đúng.
- Đo script vòng 1 trong Docker khớp lần tính local: 76/431 recall, 76/1.273 precision tối thiểu. Vòng 2 chỉ ghi một E5 ngoài mẫu hộp nên recall null, không có cơ sở tính mức cải thiện E3.
- Dữ liệu VF, ảnh camera, BEV, file cache/công cụ kỹ thuật, thông tin đăng nhập nằm ngoài hồ sơ công khai. PDF chỉ gồm văn bản và số liệu.

## Định danh bộ nhãn

[v1_freeze_manifest.json](v1_freeze_manifest.json) khóa tên tệp và SHA256. Xác định commit khóa bằng:

```powershell
git log -1 --format=%H -- ket-qua/v1_freeze_manifest.json
```

Các CSV QC5 hiện là kế hoạch kiểm và dữ liệu chờ phân xử trên đúng bộ đã khóa. Lượt người kiểm phải ghi commit đó trước khi xác nhận. Nếu đổi nhãn, tạo phiên bản mới, cập nhật hash và kiểm lại phạm vi ảnh hưởng; không sửa âm thầm bộ đã ký.
