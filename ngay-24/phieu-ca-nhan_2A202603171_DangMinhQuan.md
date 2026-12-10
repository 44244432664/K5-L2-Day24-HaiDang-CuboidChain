# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603171` — Đặng Minh Quân (Nhóm Nhom42 · phần việc L3, sprint script owner)
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html) (quan sát trực tiếp `bai-xe.jpg`, `hoi-an.jpg` và ba sơ đồ hình học trong `docs/assets/nhap-mon/`).

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Nếu mũi tên `+X` của hộp chỉ về cụm đèn hậu đỏ thì hộp bị đảo đầu (`E1`); tâm và kích thước có thể giữ nguyên khi đã khớp thân xe. | Xe đen lộ cụm đèn hậu đỏ và phần đuôi về một phía, đầu xe khuất sát hàng xe bên trái. Đèn hậu là dấu hiệu chắc chắn cho đuôi xe; không suy hướng đầu chỉ từ trục dài của cụm điểm. | Đối chiếu camera và hướng các xe cùng làn trước khi lưu; xoay `yaw` về đầu xe sau khi xác nhận. Nếu chỉ thấy trục dài điểm thì ghi ca chờ phân xử thay vì lật bừa. |
| Sơ đồ · Đáy hộp | Hộp sai đang lơ lửng với khe hở dưới đáy; cần hạ cả hộp để đáy chạm mặt nền (`E2`), không kéo riêng cạnh đáy (cách đó sẽ làm tăng chiều cao `h`). | Ở `day-hop.png`, khung sai giữ nguyên `h` nhưng nâng cả khung lên, tạo khe hở dưới lốp so với đường ngang mặt đường; điểm chạm nền đọc ở góc bên. | Hạ dọc trục `z` cho cả hộp, kiểm nền bằng Side view và cụm điểm trước khi lưu; ghi sai số đáy nếu lệch giữa 0.20–0.30 m. |
| Sơ đồ · Kích thước và tâm | Khung giữa cắt vào thân dù tâm đúng → nới các cạnh thiếu (`E3`); khung phải đủ kích thước nhưng trượt khỏi thân → dời cả hộp về tâm vật (`E7`). | Ở `kich-thuoc-va-tam.png`, khung giữa hụt hai đầu thân xe; khung phải dịch chéo lên trên phải. Trong ảnh bãi xe, phần đầu xe đen bị xe xanh phía trước che một phần. | Dùng góc cam khác hoặc cụm điểm LiDAR để nội suy phần bị che; căn tâm trước rồi kiểm lại `l/w/h` so dải tham chiếu (thứ tự nới trong `CR-02`, đang chờ duyệt). |
| Ảnh Hội An | `Pedestrian` (người đi bộ), không phải Cyclist. | Người áo tím cầm tay lái xe đạp, chân đặt trên mặt đường, đứng bên xe chứ không ngồi trên yên; Cyclist chỉ áp dụng khi người đó ngồi trên xe và đang điều khiển. | Nếu chân/yên bị che và thiếu bằng chứng thì ghi chờ kiểm thêm; xin một góc bên để xác nhận tư thế ngồi hay đứng. |
| Lô A | **`Release`** (Giao lô). | Đủ 60 mẫu hộp, `3/60 = 5%` lỗi chính, `0` lỗi nặng; đã quét đủ danh sách frame, không phát hiện `E5`, không còn ca chờ phân xử. | Đủ điều kiện ký giao lô theo thứ tự luật mục `8.5`. |
| Lô B | **`Rework`** (Sửa và kiểm lại). | Lượt quét xác minh một người ở `22 m` chưa có hộp; đây là `E5` đã xác minh ở `≤ 30 m`, tính là lỗi nặng kể cả khi tìm ra ngoài mẫu hộp. | Trả lô bổ sung hộp cho vật đó và rà các vật nhỏ/xa gần đó; sau đó lấy mẫu QC5 lại trước khi giao. |
| Lô C | **`Hold`** (Chờ kiểm). | Có một vật nghi bỏ sót, nhưng ảnh hiện tại chưa đủ căn cứ để xác minh vật thuộc phạm vi gán; chưa có căn cứ `Rework` khác. | Ghi mã frame và vị trí nghi thiếu; lấy thêm góc camera hoặc cụm điểm LiDAR tại vị trí đó để xác nhận trước khi chốt quyết định. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

- **Điều rút ra khi tự sửa:** ban đầu tôi nghĩ hộp chỉ cần kéo cạnh đáy xuống, nhưng cách sửa đúng là hạ cả hộp để đáy chạm mặt đường, giữ nguyên chiều cao `h`. Điều còn phân vân: với một vật bị che một phần, khi cụm điểm chỉ thấy một đoạn, mức tin cậy nào thì đủ để chốt kích thước và tâm của hộp. Ở phần việc L3 vòng 1, nhóm lỗi `E8` (che khuất) và `E1` (đảo đầu) là những lỗi luật script bắt yếu nhất, nên vòng 2 cần đối chiếu camera thay vì chỉ dựa vị trí trong BEV.
