# Guideline v1 — Nhom42 · Day 24

Phạm vi: tâm vật trong bán kính ngang `sqrt(x²+y²) ≤ 50 m`; đơn vị mét/radian; cuboid **Shape**, mỗi vật một hộp. Năm lớp cố định: **Car, Truck, Bus, Pedestrian, Cyclist**. Kiểm Top/Side/Front và camera trước khi lưu. Đây là bản v0 đề xuất để nhóm áp dụng và kiểm thử trên 2 frame; chưa ghi nhận nhóm đã thử hoặc coach duyệt.

| Rule ID | Quy tắc và tiêu chí kiểm |
| --- | --- |
| R-NHOM42-01 | **Che khuất:** bật `occluded` khi camera/view xác nhận vật bị vật khác che một phần, nhưng vẫn còn đủ điểm để xác định vật hoặc còn có thể nội suy; giữ đủ kích thước phần suy luận được. Ghi view và phần bị che; không suy ra che khuất chỉ từ số điểm ít. |
| R-NHOM42-02 | **Thưa điểm:** thấy ≥20% thể tích vật thì gán; mức 15–20% hoặc thấp hơn cần camera rõ/hình dạng nhận ra được và ghi bằng chứng. Nếu không đủ cơ sở, ghi ca chờ phân xử, không tạo hộp chỉ để đủ số. Ngưỡng 20% là cách nhóm vận dụng khoảng 15–20% của guideline Day 14. |
| R-NHOM42-03 | **Hướng đầu:** đối chiếu camera, căn +X hộp về đầu xe/hướng mặt người; sai số yaw mục tiêu ≤30°. Sai >30° đến 90°: E1 chính; >90°: E1 nặng. Không tự lật đầu chỉ theo trục dài của cụm điểm. |
| R-NHOM42-04 | **Đáy:** `z_bottom = z − h/2`; đo nền ngay cạnh vật ở Side/Front. Mục tiêu sai số ≤0,20 m; >0,30 m ghi E2 chính. Khoảng >0,20–0,30 m cần chỉnh/ghi chú, không đánh đồng ngưỡng mục tiêu với ngưỡng mã lỗi. |
| R-NHOM42-05 | **Car/Truck:** sedan/SUV/van chở người → Car; bán tải, xe tải, van chở hàng → Truck; rơ-moóc có hộp riêng. Mỗi ca ranh giới ghi ít nhất 1 dấu hiệu camera (thùng hàng, khoang hành khách, kết cấu thân); không phân lớp chỉ từ chiều dài. Thiếu bằng chứng → chờ phân xử. |
| R-NHOM42-06 | **Kích thước/tâm:** bao đủ vật, kiểm cả ba chiều; mục tiêu sai số mỗi chiều ≤15%. Vượt 15% hoặc ngoài dải tham chiếu Bảng 4.3 → E3 chính. Tâm lệch rõ >0,30 m là dấu hiệu E7 cần kiểm; khi so Gold, E7 dùng BEV-IoU trong [0,50; 0,70). |
| R-NHOM42-07 | **Người/xe hai bánh:** người dắt xe → Pedestrian; người đang lái/ngồi trên xe → Cyclist, hộp gồm cả người và xe. Xe hai bánh không người không gán Cyclist. Nhầm Pedestrian/Cyclist → E4 nặng. Xe buýt/xe khách/minibus chở khách → Bus. |
| R-NHOM42-08 | **Thiếu/thừa vật:** quét cả vùng chưa có hộp. Vật đủ bằng chứng bị thiếu ở ≤30 m → E5 nặng; >30–50 m → E5 chính. Hộp không có vật thật → E6 chính; giữ bằng chứng trước khi xóa. |

Mã lỗi: **E1** hướng; **E2** đáy; **E3** kích thước; **E4** lớp (chính, trừ Pedestrian/Cyclist là nặng); **E5** thiếu vật; **E6** hộp ma; **E7** tâm (chính); **E8** che khuất (nhẹ). Chưa thêm E9/E10. Ghi mỗi lỗi một dòng audit với frame/ID của bản trước lượt kiểm, mức, số đo/view, nguồn `PL`/`T`/`K1` và trạng thái sửa. Ca chưa chắc phải ghi chờ phân xử; thay đổi v1 đi qua CR.

Nguồn: lab Day 24 mục 7–8; guideline Day 14 mục 1–3. Trước vòng 1, nhóm kiểm thử 2 frame và xác nhận quy tắc; không coi pre-label là kết quả đã kiểm.


## Phiên bản vòng 2 giữ nguyên quy tắc v0

Theo xác nhận người dùng trong phiên 10/12/2026: coach chỉ xem/duyệt sau khi nộp. CR-01/02/03 vẫn cho_duyet; không có CR được áp dụng. Không có đơn A/B được giao. Phạm vi ngang 50 m và 5 lớp giữ nguyên. Đây là bản quy tắc dùng cho lượt AI trên máy phục hồi; không phải chứng nhận coach đã duyệt.

Changelog: 0 thay đổi nội dung quy tắc; bổ sung định danh phiên bản và tình trạng CR. Chỉ đưa CR vào quy tắc khi có quyết định thật của coach.
