# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603199` — Nguyễn Tuấn Hưng
- **Vai trò trong lab:** tác giả phần việc L5; phụ trách gom audit và snapshot
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html), [CP.md](../CP.md) và hồ sơ thực hành trong `ket-qua/`.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp có thể quay ngược đầu nếu `+X` chỉ về cụm đèn đỏ; cần camera xác nhận trước khi sửa | Đèn đỏ ở đuôi xe đen, biển số và phần sau xe giúp phân biệt đầu/đuôi. Nếu chỉ thấy trục dài của cụm LiDAR, bằng chứng chưa đủ để kết luận đảo đầu | Giữ tâm/kích thước rồi kiểm camera và hướng xe cùng làn; nếu vẫn không chắc, ghi ca chờ thay vì lật hộp theo trục |
| Sơ đồ · Đáy hộp | Khe hở dưới đáy là lỗi đáy `E2`, không phải lý do kéo cạnh đáy | Hình sai giữ nguyên chiều cao nhưng nâng cả hộp lên, còn vị trí bánh xe không còn chạm mặt nền | Hạ nguyên khung dọc trục `z`; sau đó kiểm lại chiều cao và đáy ở góc Side/Front |
| Sơ đồ · Kích thước và tâm | Hộp cắt thân xe là `E3`; hộp đủ kích thước nhưng lệch tâm là `E7` | Khung giữa giữ tâm nhưng cắt mép thân xe. Khung lệch có kích thước phù hợp nhưng không bao quanh tâm vật; xe đen bị xe xanh che một phần | Nới cạnh thiếu cho `E3`; dời cả khung theo cụm điểm cho `E7`; dùng thêm góc camera/BEV cho phần che |
| Ảnh Hội An | Đối chiếu hiện tại: người áo tím là `Pedestrian` | Hai tay nắm ghi-đông, chân/dép đặt trên mặt đường và tư thế không ngồi trên yên xe; đây là dấu hiệu người dắt xe hai bánh | Nếu ảnh phóng to cho thấy người ngồi trên yên hoặc điềm lái xe, cần đổi sang `Cyclist`; thiếu bằng chứng thì ghi chờ phân xử |
| Lô A | Theo tình huống bài mẫu: **Release** | 60 cuboid có 3 lỗi chính (`3/60 = 5%`), không có lỗi nặng hoặc ca chờ và đã quét đủ frame | Ở hồ sơ thực tế, Release chỉ sau khi 60 mẫu và 5 frame quét đã được xác minh; hiện hồ sơ ghi Hold |
| Lô B | Theo tình huống bài mẫu: **Rework** | Một người ở 22 m chưa có hộp là `E5` nặng trong phạm vi `<=30 m` | Tạo lại hộp tại vị trí thiếu, rà các frame tương tự và lấy mẫu QC5 lại |
| Lô C | Theo tình huống bài mẫu: **Hold** | Vật nghi bỏ sót chưa đủ bằng chứng xác nhận thuộc phạm vi gán hoặc thực sự thiếu hộp | Ghi frame/vị trí, mở thêm camera hoặc cụm điểm LiDAR; chuyển Rework chỉ sau khi xác nhận E5 |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

- Tôi đã theo sát quy trình của phần L5: tác giả ở vòng 1 và gom audit/snapshot. Vòng 1 ghi 84 dòng audit cho L5, tập trung E8 che khuất (`47`), E7 tâm (`18`) và E3 kích thước (`17`). Khi thấy hộp bị che, tôi sẽ kiểm cả hình học và bằng chứng góc nhìn thay vì suy ra lỗi từ số điểm ít.
- Việc rút ra cá nhân là ưu tiên căn đáy và tâm trước rồi kiểm kích thước. Tôi còn phân vân ở các ca người/xe hai bánh: tôi chỉ chọn `Cyclist` khi thấy tư thế ngồi hoặc bằng chứng lái xe rõ; thiếu bằng chứng thì giữ chờ phân xử.
- Theo hồ sơ hiện tại, 60 hộp mẫu đã được chuẩn bị nhưng mới còn chờ xác minh hình học/hướng/che khuất, và 5 frame quét vẫn chờ xác nhận E5. Vì vậy quyết định thực tế của lô là **Hold**, không tự kết luận Release.
