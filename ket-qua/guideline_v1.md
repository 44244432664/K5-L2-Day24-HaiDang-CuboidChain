# Guideline v1 — Nhom42 · Day 24

**Trạng thái:** bản v1 giữ nguyên baseline của v0. Các đề xuất `CR-01`…`CR-04` đang **chờ coach duyệt** và chưa được áp dụng vào vòng 2. Chỉ những thay đổi đã được duyệt mới đưa vào sử dụng; nếu chưa duyệt quy tắc nào, vòng 2 áp dụng đúng quy tắc v0.

**Phạm vi:** tâm vật trong bán kính ngang `sqrt(x²+y²) ≤ 50 m`; đơn vị mét/radian; cuboid **Shape**, mỗi vật một hộp. Năm lớp cố định: **Car, Truck, Bus, Pedestrian, Cyclist**. Kiểm Top/Side/Front và camera trước khi lưu.

## A. Quy tắc đang áp dụng (kế thừa v0)

| Rule ID | Quy tắc và tiêu chí kiểm |
| --- | --- |
| R-NHOM42-01 | **Che khuất:** bật `occluded` khi góc nhìn/camera xác nhận vật bị che một phần nhưng còn đủ điểm để xác định hoặc còn nội suy được; ghi view và phần bị che. Không suy ra che khuất chỉ từ việc điểm ít. |
| R-NHOM42-02 | **Thưa điểm:** thấy ≥20% thể tích vật thì gán; mức 15–20% hoặc thấp hơn cần camera rõ và hình dạng nhận ra được, ghi bằng chứng. Không đủ cơ sở thì ghi ca chờ phân xử, không tạo hộp cho đủ số. |
| R-NHOM42-03 | **Hướng đầu:** đối chiếu camera, căn +X hộp về đầu xe/hướng mặt người; sai số yaw mục tiêu ≤30°. Sai >30° đến 90° là E1 chính; >90° là E1 nặng. Không tự lật đầu chỉ theo trục dài của cụm điểm. |
| R-NHOM42-04 | **Đáy:** `z_bottom = z − h/2`; đo nền ngay cạnh vật ở Side/Front. Mục tiêu sai số ≤0.20 m; >0.30 m ghi E2 chính. Khoảng 0.20–0.30 m cần chỉnh hoặc ghi chú, không đánh đồng ngưỡng mục tiêu với ngưỡng mã lỗi. |
| R-NHOM42-05 | **Car/Truck:** sedan/SUV/van chở người → Car; bán tải, xe tải, van chở hàng → Truck; rơ-moóc có hộp riêng. Mỗi ca ranh giới ghi ít nhất một dấu hiệu camera (thùng hàng, khoang hành khách, kết cấu thân); không phân lớp chỉ từ chiều dài. Thiếu bằng chứng thì chờ phân xử. |
| R-NHOM42-06 | **Kích thước/tâm:** bao đủ vật, kiểm cả ba chiều; mục tiêu sai số mỗi chiều ≤15%. Vượt 15% hoặc ngoài dải tham chiếu Bảng 4.3 → E3 chính. Tâm lệch rõ >0.30 m là dấu hiệu E7 cần kiểm; khi so Gold, E7 dùng BEV-IoU trong [0.50; 0.70). |
| R-NHOM42-07 | **Người/xe hai bánh:** người dắt xe → Pedestrian; người đang lái/ngồi trên xe → Cyclist, hộp gồm cả người và xe. Xe hai bánh không người không gán Cyclist. Nhầm Pedestrian/Cyclist → E4 nặng. Xe buýt/xe khách/minibus chở khách → Bus. |
| R-NHOM42-08 | **Thiếu/thừa vật:** quét cả vùng chưa có hộp. Vật đủ bằng chứng bị thiếu ở ≤30 m → E5 nặng; >30–50 m → E5 chính. Hộp không có vật thật → E6 chính; giữ bằng chứng trước khi xóa. |

## B. Đề xuất chờ duyệt (chưa áp dụng khi chưa duyệt)

Chi tiết đầy đủ ở `ket-qua/cr_form.csv`. Các mục dưới đây chưa thay đổi quy tắc vòng 2 cho tới khi có người duyệt ghi vào `nguoi_duyet`.

| Đề xuất | Rule đề nghị chỉnh | Tóm tắt đề nghị | Bằng chứng vòng 1 | Trạng thái |
| --- | --- | --- | --- | --- |
| CR-01 | R-NHOM42-01 | Bắt buộc so footprint với hàng xóm kề cận trước khi lưu hộp hàng đợi; che/chia sẻ ≥30% phạm vi nhìn thấy thì bật `occluded` và ghi tỷ lệ + view. | 248 dòng E8 / 431 audit (57.6%) | chờ coach duyệt |
| CR-02 | R-NHOM42-06 | Căn tâm theo cụm điểm trước, rồi kiểm lại cả l/w/h so với dải tham chiếu; ghi mọi chiều ngoài dải vào audit. | E3=95, E7=70 audit | chờ coach duyệt |
| CR-03 | R-NHOM42-03 | Xác nhận đầu/đuôi bằng camera và xe cùng làn trước khi lưu hộp dài; chỉ thấy trục dài cụm điểm thì ghi chờ phân xử, không lật bừa. | E1=16 audit, đều là đảo đầu 180° | chờ coach duyệt |
| CR-04 | R-NHOM42-07 | Cần một dấu hiệu camera cho ca người cạnh xe hai bánh trước khi chọn lớp; hộp Cyclist gồm cả người và xe. | E4=2 audit (Car→Truck) | chờ coach duyệt |

## C. Changelog

- **v0:** bản gốc 8 Rule ID, 5 lớp, mã lỗi E1–E8.
- **v1:** chưa có thay đổi nào được duyệt. `CR-01`…`CR-04` là đề xuất đang chờ ở `cr_form.csv`; sau khi coach duyệt, ghi mã đề xuất đã duyệt cạnh quy tắc tương ứng và mới áp dụng cho vòng 2.

## D. Mã lỗi

**E1** hướng; **E2** đáy; **E3** kích thước; **E4** lớp (chính, trừ Pedestrian/Cyclist là nặng); **E5** thiếu vật; **E6** hộp ma; **E7** tâm (chính); **E8** che khuất (nhẹ). Chưa thêm mã E9/E10. Mỗi lỗi ghi một dòng audit với frame/ID của bản trước lượt kiểm, mức, số đo/view, nguồn `PL`/`T`/`K1` và trạng thái sửa.

Nguồn: lab Day 24 mục 7–8; guideline Day 14 mục 1–3.
