# Guideline v1 (Dự thảo chờ Coach duyệt CR) — Nhom42 · Day 24

> **Trạng thái hiệu lực:** Toàn bộ 4 đề xuất đổi quy tắc (`ĐX-01`..`ĐX-04` trong `ket-qua/cr_form.csv`) hiện đang ở trạng thái **`cho_duyet`**. Theo quy định mục 8.4 và `RULES.md`, các đề xuất chưa được Coach duyệt (`da_duyet`) **chưa được áp dụng** vào quy trình vòng 2; vòng 2 hiện vẫn áp dụng nguyên văn các tiêu chí của `guideline_v0.md` cho tới khi Coach duyệt chính thức (và gắn `ambiguous_pending=yes` cho ca biên còn chờ phân xử).

Phạm vi: tâm vật trong bán kính ngang `sqrt(x²+y²) ≤ 50 m`; đơn vị mét/radian; cuboid **Shape**, mỗi vật một hộp. Năm lớp cố định: **Car, Truck, Bus, Pedestrian, Cyclist**. Kiểm Top/Side/Front, camera trước khi lưu và chạy cổng QC `ket-qua/checks.py` trước khi xuất snapshot vòng 2.

| Rule ID | Quy tắc và tiêu chí đang hiệu lực (theo `v0`, chờ duyệt `ĐX`) |
| --- | --- |
| R-NHOM42-01 | **Che khuất:** bật `occluded` khi camera/view xác nhận vật bị vật khác che một phần, nhưng vẫn còn đủ điểm để xác định vật hoặc còn có thể nội suy; giữ đủ kích thước phần suy luận được. Ghi view và phần bị che; không suy ra che khuất chỉ từ số điểm ít. |
| R-NHOM42-02 | **Thưa điểm:** thấy ≥20% thể tích vật thì gán; mức 15–20% hoặc thấp hơn cần camera rõ/hình dạng nhận ra được và ghi bằng chứng. Nếu không đủ cơ sở, ghi ca chờ phân xử, không tạo hộp chỉ để đủ số. Ngưỡng 20% là cách nhóm vận dụng khoảng 15–20% của guideline Day 14. |
| R-NHOM42-03 | **Hướng đầu:** đối chiếu camera, căn +X hộp về đầu xe/hướng mặt người; sai số yaw mục tiêu ≤30°. Sai >30° đến 90°: E1 chính; >90°: E1 nặng. Không tự lật đầu chỉ theo trục dài của cụm điểm. *(Đề xuất bổ sung `ĐX-03`: chờ Coach duyệt)* |
| R-NHOM42-04 | **Đáy:** `z_bottom = z − h/2`; đo nền ngay cạnh vật ở Side/Front. Mục tiêu sai số ≤0,20 m; >0,30 m ghi E2 chính. Khoảng >0,20–0,30 m cần chỉnh/ghi chú, không đánh đồng ngưỡng mục tiêu với ngưỡng mã lỗi. *(Đề xuất `ĐX-01` về vỉa hè nâng cao: chờ Coach duyệt)* |
| R-NHOM42-05 | **Car/Truck:** sedan/SUV/van chở người → Car; bán tải, xe tải, van chở hàng → Truck; rơ-moóc có hộp riêng. Mỗi ca ranh giới ghi ít nhất 1 dấu hiệu camera (thùng hàng, khoang hành khách, kết cấu thân); không phân lớp chỉ từ chiều dài. Thiếu bằng chứng → chờ phân xử. *(Đề xuất `ĐX-04`: chờ Coach duyệt)* |
| R-NHOM42-06 | **Kích thước/tâm:** bao đủ vật, kiểm cả ba chiều; mục tiêu sai số mỗi chiều ≤15%. Vượt 15% hoặc ngoài dải tham chiếu Bảng 4.3 → E3 chính. Tâm lệch rõ >0,30 m là dấu hiệu E7 cần kiểm; khi so Gold, E7 dùng BEV-IoU trong [0,50; 0,70). |
| R-NHOM42-07 | **Người/xe hai bánh:** người dắt xe → Pedestrian; người đang lái/ngồi trên xe → Cyclist, hộp gồm cả người và xe. Xe hai bánh không người không gán Cyclist. Nhầm Pedestrian/Cyclist → E4 nặng. Xe buýt/xe khách/minibus chở khách → Bus. |
| R-NHOM42-08 | **Thiếu/thừa vật:** quét cả vùng chưa có hộp. Vật đủ bằng chứng bị thiếu ở ≤30 m → E5 nặng; >30–50 m → E5 chính. Hộp không có vật thật → E6 chính; giữ bằng chứng trước khi xóa. *(Đề xuất `ĐX-02` lọc hộp ma cây/ego ngay ở T/K1: chờ Coach duyệt)* |

## Changelog v0 → v1

| Mã đề xuất | Rule ID | Trạng thái | Người duyệt | Nội dung thay đổi / phạm vi áp dụng |
| --- | --- | --- | --- | --- |
| `ĐX-01` | `R-NHOM42-04` | `cho_duyet` | Chờ Coach duyệt | **Chưa áp dụng:** đề xuất đo nền hẹp `<= 1,5 m` cho vỉa hè/làn xe đạp nâng cao (`s01f52 #6610`). Hiện vẫn giữ quy tắc `v0` và gắn `ambiguous_pending=yes` khi gặp ca vỉa hè nâng. |
| `ĐX-02` | `R-NHOM42-08` | `cho_duyet` | Chờ Coach duyệt | **Chưa áp dụng:** đề xuất bắt buộc xóa hộp ma ego `< 3,6 m`, hộp lơ lửng và bụi cây không xác nhận trên camera ngay từ lượt `T`/`K1`. |
| `ĐX-03` | `R-NHOM42-03` | `cho_duyet` | Chờ Coach duyệt | **Chưa áp dụng:** đề xuất kiểm chéo hướng `+X` với xe cùng làn + chạy `R_HUONG` trước khi xuất `_T`/`_K1`. |
| `ĐX-04` | `R-NHOM42-05` | `cho_duyet` | Chờ Coach duyệt | **Chưa áp dụng:** đề xuất nới đủ kích thước `Truck >= 4,8 m` / `Bus >= 9,5 m` ngay khi đổi lớp từ `Car`. |

- **Lịch vòng 2 (`schedule_r2.csv`):** giữ nguyên tác giả `T` và 6 frame của từng phần việc, đổi chỗ cặp `K1`/`K2` ở cả `L1`–`L5`. Chưa áp dụng đơn đổi yêu cầu của khách (`mục 9.2`) do chưa có thông báo từ Coach.
