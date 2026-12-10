# Báo cáo thành viên v0 — Nhom42 · Day 24 (CP06)

**Cơ sở đo:** số dòng audit vòng 1 trong từng phần việc, lấy từ `ket-qua/audit_log_r1.csv` và `ket-qua/audit_report_r1.json`. Vòng 2 đo lại trên cùng định nghĩa (dòng audit theo phần việc), cùng đơn vị (lỗi trên hộp) và cùng cơ sở so sánh: bản v0 là `r1_L<n>_K2.csv`, bản v1 là `r2_L<n>_K2.csv`.

**Lưu ý duyệt:** các đề xuất đổi guideline `CR-01`…`CR-04` đang chờ coach duyệt ở `cr_form.csv`; chưa duyệt thì vòng 2 áp dụng quy tắc v0. Mục tiêu dưới đây chốt trước khi làm vòng 2, cần nhóm/coach xác nhận số liệu.

## 1. Điểm yếu, hành động và mục tiêu vòng 2

| Mã HV | Thành viên | Vai trò vòng 1 | Điểm yếu (số liệu vòng 1) | Hành động đo được | Mục tiêu v1 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| 2A202603050 | Cao Quang Linh | T L1 · K1 L5 · Phụ trách guideline/mã lỗi | Phần L1 có 108 dòng audit: E8 56 (51.9%), E3 28, E7 19, E1 4, E4 1; khi K1 L5 còn sót 2 E1. | Trước khi lưu hộp hàng đợi, so footprint với hàng xóm kề cận và bật `occluded` khi ≥30% phạm vi nhìn thấy bị che; sau khi căn tâm, kiểm lại l/w/h so với dải tham chiếu; K1 đối chiếu hướng đầu với xe cùng làn. | Lỗi audit L1 ≤ 75 (từ 108); E8 L1 ≤ 40; sót E1/E4 khi K1 L5 ≤ 1 ca. |
| 2A202603166 | Đặng Quốc Thái | T L2 · K1 L1 | Phần L2 có 91 dòng audit: E8 58 (63.7%), E3 20, E7 10, E1 3; K1 L1 sót 4 E1 và 1 E4. | Ở lượt K1, làm một pass hướng đầu/lớp cho hộp dài và người–xe hai bánh; soi ranh giới Car/Truck và Pedestrian/Cyclist bằng camera trước khi duyệt. | Lỗi audit L2 ≤ 65; E8 L2 ≤ 40; sót E1/E4 khi K1 L1 ≤ 1 ca. |
| 2A202603171 | Đặng Minh Quân | T L3 · K1 L2 · Phụ trách sprint script | Phần L3 có 79 dòng audit: E8 52 (65.8%), E7 11, E3 11, E1 4, E4 1; K1 L2 sót 3 E1. Luật vòng 1 recall E8 = 0.008, E1 = 0.125. | Kiểm che khuất trên camera thay vì chỉ dựa gần/xa trong BEV; cập nhật luật E8/E1 cho vòng 2; đối chiếu hướng đầu với xe cùng làn. | Lỗi audit L3 ≤ 55; E8 L3 ≤ 35; E7 L3 ≤ 8. |
| 2A202603190 | Nguyễn Hải Đăng | T L4 · K1 L3 · Phụ trách QC5 | Phần L4 có 69 dòng audit: E8 35, E3 19, E7 12, E1 3; K1 L3 sót 4 E1 và 1 E4. | K1 tách riêng một pass hướng đầu/lớp cho hộp dài và người–xe hai bánh; tác giả kiểm cả ba chiều sau khi căn tâm. | Lỗi audit L4 ≤ 50; E3 L4 ≤ 12; sót E1/E4 khi K1 L3 ≤ 1 ca. |
| 2A202603199 | Nguyễn Tuấn Hưng | T L5 · K1 L4 · Phụ trách gom audit/snapshot | Phần L5 có 84 dòng audit: E8 47, E7 18 (E7 cao nhất nhóm), E3 17, E1 2; K1 L4 sót 3 E1. | Căn tâm theo cụm điểm và đo lệch tâm trước khi lưu, rồi mới kiểm kích thước; K1 đối chiếu hướng đầu với xe cùng làn. | Lỗi audit L5 ≤ 60; E7 L5 ≤ 10. |

## 2. Số liệu nền vòng 1

| Phần | Tác giả | Số hộp `r1_T` | Dòng audit | E1 | E3 | E4 | E6 | E7 | E8 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | 2A202603050 | 163 | 108 | 4 | 28 | 1 | 0 | 19 | 56 |
| L2 | 2A202603166 | 157 | 91 | 3 | 20 | 0 | 0 | 10 | 58 |
| L3 | 2A202603171 | 140 | 79 | 4 | 11 | 1 | 0 | 11 | 52 |
| L4 | 2A202603190 | 128 | 69 | 3 | 19 | 0 | 0 | 12 | 35 |
| L5 | 2A202603199 | 143 | 84 | 2 | 17 | 0 | 0 | 18 | 47 |

Ghi chú: E2, E5, E6 không có dòng audit vòng 1 nên không có mẫu số cho các mã này; số `0` trong bảng nghĩa là không có dòng audit, chứ không phải đã kiểm và sạch lỗi. Số dòng audit tính trên ca `(frame, hộp, mã lỗi)`, không nhân đôi một hộp cho nhiều lần sửa.

## 3. Cách tính mức đạt mục tiêu

Với mỗi thành viên, tỷ lệ đạt mục tiêu vòng 2:

```
tỷ lệ đạt = (số lỗi v1 − số lỗi v0) / (mục tiêu − số lỗi v0),  kẹp trong [0, 1]
```

- Nếu bản v1 đạt hoặc tốt hơn mục tiêu thì tỷ lệ = 1; nếu vẫn bằng/vùng xấu hơn vòng 1 thì tỷ lệ = 0.
- Đo trên cùng phần việc, cùng định nghĩa dòng audit và cùng ngưỡng mã lỗi; không đổi đơn vị hay cách đếm giữa hai vòng.
- Điểm cải thiện của nhóm = 7 điểm × trung bình tỷ lệ đạt của tất cả thành viên (theo RUBRIC mục cách tính 7 điểm cải thiện).

## 4. Liên hệ với guideline

- Các điểm yếu chủ đạo là E8 che khuất và E3 kích thước, tiếp theo E7 tâm; E1 chủ yếu là đảo đầu 180° cần camera xác nhận.
- Đề xuất chỉnh quy tắc tương ứng ở `cr_form.csv` (`CR-01` che khuất, `CR-02` kích thước/tâm, `CR-03` hướng đầu, `CR-04` người–xe hai bánh). Chỉ áp dụng mục nào được coach duyệt; `guideline_v1.md` ghi trạng thái duyệt của từng mã đề xuất.
