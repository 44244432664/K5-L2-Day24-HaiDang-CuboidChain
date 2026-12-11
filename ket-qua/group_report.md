# Báo cáo nhóm Day24 - Nhom42

**Kết quả cuối: Release theo xác nhận người kiểm Nguyễn Hải Đăng; manual v4 có 407 cuboid / 30 frame, 405 cuboid trong 50 m.** Ngày cập nhật: 11/12/2026.

## 1. Phạm vi và cách tổ chức

Nhóm gồm Cao Quang Linh (L1), Đặng Quốc Thái (L2), Đặng Minh Quân (L3), Nguyễn Hải Đăng (L4), Nguyễn Tuấn Hưng (L5). Mỗi phần có 6 frame; năm lớp Car, Truck, Bus, Pedestrian, Cyclist; phạm vi tâm hộp ≤50 m theo mặt phẳng ngang. Lịch T → K1 → K2 và việc đổi K1/K2 vòng 2 tại [TEAM](TEAM.md), [schedule.csv](schedule.csv), [schedule_r2.csv](schedule_r2.csv).

Guideline v1 giữ quy tắc v0; 3 CR chưa áp dụng. Hồ sơ có 35 snapshot r0/r1/r2.

## 2. Số liệu qua các phiên bản

| Phần · tác giả theo lịch | r0 | r1 K2 | r2 K2 lịch sử | Manual v4 | Trong 50 m v4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| L1 · Cao Quang Linh | 194 | 163 | 163 | 92 | 91 |
| L2 · Đặng Quốc Thái | 208 | 157 | 157 | 72 | 71 |
| L3 · Đặng Minh Quân | 163 | 140 | 140 | 84 | 84 |
| L4 · Nguyễn Hải Đăng | 150 | 128 | 129 | 78 | 78 |
| L5 · Nguyễn Tuấn Hưng | 185 | 143 | 143 | 81 | 81 |
| **Tổng** | **900** | **731** | **732** | **407** | **405** |

Phân bố cuối: **322 Car, 50 Cyclist, 16 Pedestrian, 13 Truck, 6 Bus**. Hai hộp #4654/#5338 ngoài 50 m không tham gia mẫu QC.

Chi phí quy đổi prelabel → r1 theo `0,3×xóa + 0,5×sửa + thêm`: **191.2 đơn vị**.

## 3. Số liệu audit

Audit r1: **431 dòng**; E8=248, E3=95, E7=70, E1=16, E4=2; nguồn PL=390, T=41.

| Thành viên | E3 nguồn T r1 /10 hộp T | Mục tiêu E3 đề xuất trước r2 /10 hộp | E3 r2 tương đương / mức đạt |
| --- | ---: | ---: | --- |
| Cao Quang Linh | 11/163×10 = 0.6748 | ≤0.3374 | null / chưa đo |
| Đặng Quốc Thái | 4/157×10 = 0.2548 | ≤0.1274 | null / chưa đo |
| Đặng Minh Quân | 2/140×10 = 0.1429 | ≤0.0714 | null / chưa đo |
| Nguyễn Hải Đăng | 5/128×10 = 0.3906 | ≤0.1953 | null / chưa đo |
| Nguyễn Tuấn Hưng | 5/143×10 = 0.3497 | ≤0.1748 | null / chưa đo |

## 4. Script

Script có 7 luật: R_DAY, R_SIZE, R_PTS, R_DUPLICATE, R_AXIS, R_CENTER, R_GROUND_ONLY. Trên snapshot T/K1 trước sửa, r1 khớp 76/431 audit: recall **17,63%**, precision tối thiểu 76/1273 = **5,97%**. R2: **1259 cờ**, recall **null** do chưa có audit hộp so được. Manual v4: **371 dòng cờ / 405 hộp trong phạm vi**. [Báo cáo script](script_report.md).

## 5. Review và nghiệm thu cuối

| Lượt review của Nguyễn Hải Đăng | Xóa | Thêm | Chỉnh |
| --- | ---: | ---: | ---: |
| Lượt đầu | 320 | 7 | 48 (17 đổi lớp) |
| Lượt cuối | 15 | 1 | 11 |

[Log lượt cuối](human_final_changes.csv), [nguồn xác nhận](HUMAN_FINAL_REVIEW.md).

Mẫu QC cuối: **60 ID duy nhất, 12/L, seed 42, 15 hộp frame khó**. Năm frame quét E5: s04f23, s04f38, s04f46, s05f42, s05f07. Số lỗi nặng/chính/nhẹ và ca chờ còn lại được người kiểm báo: **0/0/0/0**. Verdict: **Release theo xác nhận Nguyễn Hải Đăng**. [Quyết định](decision.md), [mẫu QC](qc5.csv), [quét E5](qc5-frames.csv).

Gold/F1, E3 r2 tương đương, mức đạt mục tiêu E3 và năng suất theo thời gian: **null/chưa đo**.

[Báo cáo cá nhân](personal/README.md) · [Số liệu cuối](final_lab_summary.json).
