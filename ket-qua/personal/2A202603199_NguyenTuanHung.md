# Báo cáo cá nhân Day24 - Nguyễn Tuấn Hưng

Mã: 2A202603199. Nhóm: Nhom42. Ngày tổng hợp: 11/12/2026. Trách nhiệm: Gom audit và snapshot.

Vòng 1: L3 vai K2, L4 vai K1, L5 vai T. Vòng 2: L3 vai K1, L4 vai K2, L5 vai T.

| Chỉ số phần L5 | Kết quả |
| --- | --- |
| Prelabel r0 / r1 K2 / r2 K2 | 185 / 143 / 143 hộp |
| Prelabel → r1: giữ / sửa / xóa / thêm | 100 / 33 / 52 / 10 hộp |
| Chi phí quy đổi `0,3×xóa + 0,5×sửa + thêm` | 42.1 đơn vị |
| Audit nguồn T vòng 1 | E3=5, E7=1, E8=1; tổng 7 dòng |
| E3 nguồn T vòng 1 /10 hộp T trong 50 m | 5/143×10 = 0.3497 |
| Mục tiêu E3 đề xuất trước r2 /10 hộp | ≤0.1748 |
| E3 r2 tương đương / mức đạt mục tiêu | null / chưa đo |
| Manual v4 / trong 50 m | 81 / 81 hộp |

Kết quả nhóm: **407 hộp / 30 frame; 405 hộp trong 50 m**. Mẫu QC: **60 hộp, 12/L, seed 42, 15 hộp frame khó**; quét E5: **5 frame**. Verdict: **Release theo xác nhận Nguyễn Hải Đăng**.

Gold/F1 và năng suất theo thời gian: **null/chưa đo**.

Nguồn: [phiếu cá nhân](../../ngay-24/phieu-ca-nhan_2A202603199_NguyenTuanHung.md), [audit r1](../audit_log_r1.csv), [số liệu cuối](../final_lab_summary.json), [mẫu QC](../manual_v4_qc_freeze.json), [quyết định](../decision.md).
