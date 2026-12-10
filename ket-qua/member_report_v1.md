# Báo cáo sau lượt AI vòng 2

Đã lưu 15 snapshot thật từ CVAT task 41–45, dùng lịch đổi K1/K2 và quy tắc v0 được giữ nguyên trong guideline_v1.md. Lượt AI không thay thế việc người kiểm chịu trách nhiệm và xác nhận các ca cuối.

| Phần | Hộp r1 K2 | Hộp r2 K2 | Thay đổi đã lưu | Mức đạt mục tiêu E3 |
| --- | ---: | ---: | --- | --- |
| L1 | 163 | 163 | 0 | null |
| L2 | 157 | 157 | 0 | null |
| L3 | 140 | 140 | 0 | null |
| L4 | 128 | 129 | +1 Bus | null |
| L5 | 143 | 143 | 0 | null |

1. Tổng hộp tăng 731 lên 732 nhờ một Bus tại s05f42; 731 hộp nằm trong phạm vi ngang 50 m ở v1.
2. Camera second opinion trên 400 ca: 150 hỗ trợ lớp, 40 xung đột/hỗn hợp, 210 không ghép detection. Không suy ra đúng hình học từ hỗ trợ lớp hoặc suy ra hộp ma từ không detection.
3. Chưa có lượt kiểm hình học đủ so sánh với baseline E3 nguồn T, nên kết quả vòng 2/mức đạt mục tiêu để null, không lấy 0 lỗi ghi trong audit làm bằng chứng giảm 100%. Khi số liệu đủ: clip((r2-r1)/(target-r1),0,1), cùng định nghĩa lỗi/10 hộp T trong phạm vi và ghi ảnh hưởng đổi K1/K2.

Mục tiêu v0 do AI đề xuất trước lượt 2; chưa có xác nhận từng thành viên. Năng suất theo thời gian thực chưa đo nên không dùng lịch giả định làm số phút thực tế.
