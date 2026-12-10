# Báo cáo script Day 24

Nguồn: `script_eval_r1.json`, `flags_eval_r1.csv`, audit vòng 1 và 10 snapshot r1 T/K1 trước sửa. Các audit này được tạo bởi quy trình AI/model ghi trong `session.md`; số đo là mức khớp audit đó, chưa phải precision so với nhãn người độc lập hoặc Gold.

## Kết quả vòng 1

- Audit so được: 431/431; ngoài mẫu: 0.
- Cờ duy nhất theo snapshot/frame/ID/mã lỗi: 1.273; khớp audit: 76.
- Recall: 76/431 = 17,63% (JSON làm tròn 0,176).
- Precision tối thiểu: 76/1.273 = 5,97% (JSON 0,060).
- Không gọi 1.197 cờ chưa khớp là cờ nhầm: có thể là lỗi audit bỏ sót hoặc heuristic sai. Phải xem đúng snapshot trước khi phân xử.

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 16 | 39 | 1 | 1/16 | 1/39 |
| E2 | 0 | 260 | 0 | null (0/0) | 0/260 |
| E3 | 95 | 8 | 8 | 8/95 | 8/8 |
| E4 | 2 | 0 | 0 | 0/2 | null (0/0) |
| E6 | 0 | 46 | 0 | null (0/0) | 0/46 |
| E7 | 70 | 920 | 67 | 67/70 | 67/920 |
| E8 | 248 | 0 | 0 | 0/248 | null (0/0) |

E5 không được đo bởi luật duyệt hộp: không thể phát hiện mọi vật chưa có hộp từ danh sách hộp. Không diễn giải thiếu dòng E5 là không có E5.

| Luật | Cờ | Khớp | Precision tối thiểu | Dùng thế nào |
| --- | ---: | ---: | --- | --- |
| R_DAY | 260 | 0 | 0/260 | Starter p05 nền có thể nhầm vỉa hè/dốc; chỉ gắn cờ |
| R_SIZE | 8 | 8 | 8/8 | Dải tham chiếu bắt biên lớn; không bắt mọi sai số tương đối so với vật |
| R_PTS | 29 | 0 | 0/29 | <5 điểm, yêu cầu camera; không xóa tự động |
| R_DUPLICATE | 0 | 0 | null (0/0) | IoU BEV xoay >0,3 + giao chiều z; cùng lớp; cờ E6 |
| R_AXIS | 39 | 1 | 1/39 | PCA lệch trục >30°, ≥30 điểm, tỷ lệ trị riêng ≥4; không phân biệt đầu/đuôi |
| R_CENTER | 920 | 67 | 67/920 | Median bề mặt thấy được có bias; dùng để AI gom ca, không tự dời tâm |
| R_GROUND_ONLY | 17 | 0 | 0/17 | P95 điểm ≤nền+0,25 m; chỉ ứng viên hộp ma |

R_CENTER có recall cao cho E7 nhưng cờ dư nhiều; không nên làm cổng bắt buộc người kiểm từng dòng. R_SIZE hiện khớp audit tốt nhất nhưng chỉ có 8 ca; không suy rộng thành độ chính xác 100% trên toàn lô. E8 chưa có detector đủ căn cứ; E1/E4 cần camera. Chưa chọn luật bằng Gold và chưa chỉnh ngưỡng để tăng điểm trên cùng audit.

## Ví dụ và cách phân xử

Các cờ thật theo audit và cờ chưa khớp có đầy đủ `snapshot` trong `flags_eval_r1.csv`. Lọc `khop_audit=1` để chọn tới 3 ca minh họa; lấy 2 ca `khop_audit=0` để kiểm bằng camera/BEV trước kết luận. Trong phiên này chưa xác nhận hai cờ nhầm bằng quan sát đúng snapshot; không gán nhãn giả cho đủ ví dụ.

Các ca tự tạo được kiểm trong `tests/test_team_automation.py`: trùng hộp có giao z, không trùng khi khác tầng z; PCA không tự nhận ra yaw đảo π; chỉnh đáy chỉ được đề xuất khi đủ nền hai phía và không sửa đối tượng đầu vào; mẫu QC không trùng và đủ quota. Đây là minh họa tổng hợp, không trộn vào tử số/mẫu số dữ liệu thật.

## Cổng vòng 2

AI chạy toàn bộ luật, xem bằng chứng rồi ghi từng cờ là sửa/giữ có lý do/chờ. Chỉ thay đổi nhãn khi đủ bằng chứng; cờ không đồng nghĩa lỗi thật. Một kiểm đáy nháp chặt hơn đã chạy trên r1 K2 nhưng không có ca đạt đủ điều kiện, nên không có sửa đáy tự động. Rà toàn cảnh riêng cho E5 và đối chiếu thuộc tính E8 với camera. Xuất snapshot sau lưu thật trên CVAT; chưa chạy r2 vì CVAT chưa phục vụ trên máy này.

Chạy lại số đo r2 trên T/K1 của vòng 2, không đo trên K2. Giữ nguyên định nghĩa luật nếu so sánh trực tiếp; nếu đổi sau phản hồi thì version/hash script và báo riêng. Hướng dẫn đầy đủ trong `QUAN_LY_LAB.md`.

## Ba cờ khớp nhật ký để mở kiểm độc lập

| Snapshot trước sửa | Frame và hộp | Mã | Luật |
| --- | --- | --- | --- |
| r1_L1_T.csv | s01f52 #6604 | E3 | R_SIZE |
| r1_L1_T.csv | s01f01 #6572 | E7 | R_CENTER |
| r1_L4_K1.csv | s03f11 #7202 | E1 | R_AXIS |

Các ví dụ trên khớp audit đã có; chưa coi đó là kết luận kiểm người độc lập trong phiên này. Hai cờ không khớp vẫn chờ kiểm, không tự gọi là cờ nhầm.

## Đo vòng 2 trên máy phục hồi

Đã xuất 15 snapshot r2 từ CVAT task 41–45, chạy cổng cho từng lượt và ghi `qc_gate_r2.csv`. Bus thiếu tại s05f42 được thêm ở K1 L4. `script_eval_r2.json` đo 10 snapshot T/K1: 1.259 cờ, 0 audit so được, 1 E5 ngoài mẫu vì không có hộp trước sửa. Recall là `null`; precision tối thiểu 0/1.259 phản ánh audit chỉ ghi E5, không chứng minh mọi cờ sai. Không dùng số này để tuyên bố script kém đi hay chất lượng nhãn tốt lên. AI dùng YOLO26s/Docker làm bằng chứng lớp ở 210 camera; hình học và che khuất vẫn cần phân xử. Memo hiện là Hold.


Bản CP5/CP6 trên `main` trước merge được giữ nguyên tại [history/main-cp6](history/main-cp6/README.md); xem ghi chú để đối chiếu đúng phiên bản luật, số đo và CR.
