# Điểm yếu và mục tiêu trước vòng 2

Nguồn: `audit_log_r1.csv` (431 dòng), `audit_report_r1.json`, `schedule.csv`. Dòng audit do công cụ kỹ thuật tạo theo session; không suy ra người thật đã thực hiện các quan sát đó. Bảng dưới dùng phân loại nguồn T của audit, không quy toàn bộ 390 lỗi nguồn PL thành lỗi cá nhân. Không xếp hạng thành viên.

## Mã lỗi nguồn T theo tác giả

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2A202603050 | 2 | 0 | 11 | 0 | 0 | 0 | 2 | 2 | 17 |
| 2A202603166 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 1 | 5 |
| 2A202603171 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 4 |
| 2A202603190 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 3 | 8 |
| 2A202603199 | 0 | 0 | 5 | 0 | 0 | 0 | 1 | 1 | 7 |

## Lỗi K1 bỏ lọt theo hồ sơ, K2 mới bắt

| K1 | E1 | E4 | Tổng |
| --- | ---: | ---: | ---: |
| 2A202603050 | 2 | 0 | 2 |
| 2A202603166 | 4 | 1 | 5 |
| 2A202603171 | 3 | 0 | 3 |
| 2A202603190 | 4 | 1 | 5 |
| 2A202603199 | 3 | 0 | 3 |

Tổng 18 dòng lượt 3. Audit không ghi dòng `nguon_loi=K1`; đây là 0 dòng quy nguồn K1 trong audit, không phải chứng minh không ai gây lỗi mới. Cần chuyển tiếp Gold sau khi coach mở để nhận xét gây thêm đúng/sai.

## Mục tiêu đề xuất cần mỗi người xác nhận trước khi bắt đầu r2

Định nghĩa chung: số lỗi E3 nguồn T duy nhất theo `(round,lat,frame,box_id,ma_loi,nguon_loi)`, tìm ở lượt 2/3, trên 10 hộp trong snapshot T **trong phạm vi ngang 50 m**. Chốt script/định nghĩa trước r2; báo rõ thay reviewer và số hộp. Số T vòng 1 trong phạm vi: L1=163, L2=157, L3=140, L4=128, L5=143. Riêng K2 L1 còn 162 hộp trong phạm vi; không dùng mẫu số K2 để tính baseline lượt T.

| Thành viên | Điểm yếu có số | Hành động đo được do công cụ kỹ thuật chuẩn bị trước | Chỉ số v0 / 10 hộp | Mục tiêu r2 / 10 hộp |
| --- | --- | --- | ---: | ---: |
| Linh · L1 | E3 nguồn T: 11/17 lỗi nguồn T | công cụ kỹ thuật đối chiếu cả 3 chiều với cụm điểm và camera, người xem ngoại lệ | 11/163×10 = 0,6748 | ≤0,3374 |
| Thái · L2 | E3 nguồn T: 4/5 | Như trên; thêm kiểm van chở hàng/chở người khi kích thước bất thường | 4/157×10 = 0,2548 | ≤0,1274 |
| Quân · L3 | E3 nguồn T: 2/4 | Kiểm kích thước trước lưu; đo riêng ca script bắt và ca bỏ sót | 2/140×10 = 0,1429 | ≤0,0714 |
| Đăng · L4 | E3 nguồn T: 5/8 | Ưu tiên đối chiếu ba frame có tham chiếu Day13, không sao chép đáp án cũ | 5/128×10 = 0,3906 | ≤0,1953 |
| Hưng · L5 | E3 nguồn T: 5/7 | Hình học fit có kiểm tra nền, người xác nhận ca biên/che khuất | 5/143×10 = 0,3497 | ≤0,1748 |

Mục tiêu giảm 50% ở cả năm L là đề xuất lập trước r2, chưa phải cam kết của thành viên. Dùng giá trị phân số đầy đủ để tính điểm, không dùng số làm tròn trong bảng. Nếu số hộp/phạm vi/guideline thay đổi, ghi riêng và không tuyên bố cải thiện so sánh được khi định nghĩa đã đổi.

## Lỗi lặp lại và CR

E8=248 → CR-01; rủi ro mặt nền/fit hình học → CR-02 (chưa có E2 xác minh trong audit); E1=16, cả 16 dòng ở lượt 3 → CR-03. Các CR đều chờ coach. Báo cáo v1 sau r2 phải thêm số thật và ba kết luận có số; hiện chưa có cơ sở điền cải thiện hay năng suất theo thời gian.


Bản CP5/CP6 trước merge được giữ nguyên tại [history/main-cp6](history/main-cp6/README.md); xem ghi chú để đối chiếu đúng phiên bản luật, số đo và CR.
