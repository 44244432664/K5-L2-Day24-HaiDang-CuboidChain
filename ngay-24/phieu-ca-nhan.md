# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603050` — Cao Quang Linh (Nhóm Nhom42 · phần việc L1)
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html) (đối chiếu trực tiếp `bai-xe.jpg`, `hoi-an.jpg` và 3 sơ đồ hình học trong `docs/assets/nhap-mon/`).

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Lỗi ngược đầu 180° (`E1` nặng) nếu mũi tên `+X` chỉ ra phía cụm đèn đỏ | Xe đen ở giữa lộ rõ cụm đèn hậu đỏ và biển số vàng quay sang phải ra phía lối đi; đầu xe khuất về bên trái sát hàng cây | Giữ nguyên tâm và kích thước nếu đã khớp; xoay `yaw` 180° để mũi tên `+X` hướng về đầu xe bên trái theo ảnh camera |
| Sơ đồ · Đáy hộp | Lỗi đáy lơ lửng (`E2` chính nếu lệch `> 0,30 m`) | Hộp sai giữ nguyên chiều cao `h` nhưng toàn bộ khung bị nâng lên tạo khe hở dưới lốp so với đường ngang mặt đường (`day-hop.png`), giống điểm chạm gạch lát ở bánh xe đen | Hạ đồng thời cả hộp dọc trục `z` cho đáy chạm đúng mặt nền đường; không kéo riêng mặt đáy làm tăng sai chiều cao `h` |
| Sơ đồ · Kích thước và tâm | Khung giữa sai kích thước (`E3`); khung phải sai tâm (`E7`) | Ở `kich-thuoc-va-tam.png`, khung giữa giữ tâm nhưng cắt hụt hai đầu thân xe; khung phải đủ kích thước nhưng tâm dịch chéo lên trên phải. Trong `bai-xe.jpg`, phần đầu xe đen bị xe van xanh phía trước che một phần | Nới các cạnh thiếu ở khung `E3`; dời nguyên cả khung `E7` về tâm vật. Trên CVAT dùng thêm `BEV`/LiDAR và góc cam khác để nội suy phần đầu bị che (`R-NHOM42-01`) |
| Ảnh Hội An | `Pedestrian` (người đi bộ) | Người phụ nữ mặc áo tím đội nón lá đứng bên cạnh xe đạp chở hàng, hai tay nắm ghi-đông nhưng **cả hai bàn chân đi dép đỏ đều đặt trên mặt đường**, không ngồi lên yên xe; khác hẳn hai người đang ngồi chạy xe phía sau bên phải | Nếu góc nhìn chính bị xe khác che mất bàn chân/yên xe khiến chưa rõ tư thế, chuyển `chờ kiểm thêm` và mở thêm góc camera ngang thấp hoặc góc trước/sau |
| Lô A | **`Release`** (Giao lô) | Đủ `60` mẫu hộp (`3/60 = 5,0%` lỗi chính, `0` lỗi nặng), đã quét đủ danh sách frame không phát hiện `E5`, `0` ca chờ phân xử | Đủ điều kiện ký giao lô theo thứ tự luật mục `8.5` |
| Lô B | **`Rework`** (Sửa và kiểm lại) | Mẫu hộp `3/60 = 5,0%` nhưng lượt quét frame xác minh **1 người ở `22 m` (`<= 30 m`) chưa có hộp** → đây là lỗi `E5` nặng theo quy ước phạm vi `<= 30 m` | Trả lô sửa dứt điểm `E5` nặng tại frame phát hiện (và các lỗi chính đã ghi), sau đó lấy mẫu QC 5 lại trước khi giao |
| Lô C | **`Hold`** (Chờ kiểm) | Có `1` vật nghi bỏ sót nhưng ảnh hiện có chưa đủ căn cứ xác minh vật thuộc phạm vi gán (`<= 50 m`) hay đủ điểm, chưa có căn cứ `Rework` khác | Giữ trạng thái `Hold`; ghi rõ mã frame, tọa độ nghi thiếu rồi kiểm thêm góc camera khác hoặc cụm điểm LiDAR tại vị trí đó trước khi chốt quyết định |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

- **Điều rút ra khi tự sửa/chỉnh chuẩn:** trước đây dễ có thói quen chỉnh nhanh một mặt hộp hoặc nhìn một góc camera gần; sau khi đối chiếu `day-hop.png` và `bai-xe.jpg`, luôn kiểm đồng thời cụm điểm LiDAR ở `Side/BEV` để hạ nguyên hộp (giữ đúng `h`) khi chỉnh đáy và nới đủ chiều cho phần xe bị che. Ngoài ra, đối chiếu ca người dắt xe ở `hoi-an.jpg` (`Pedestrian`) với ca thực tế ở phần việc `L1` (`s01f52 #6604`: người ngồi lái xe máy điện có đèn hậu nhưng bị gán nhầm `Pedestrian`) cho thấy ranh giới `Pedestrian` / `Cyclist` dễ nhầm ở khoảng `> 30 m` và luôn cần zoom rõ tư thế chân/yên xe/đèn hậu trước khi chốt nhãn.
