# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603190` — Nguyễn Hải Đăng (Nhóm Nhom42)
- **Vai trò trong lab:** tác giả phần việc `L4`; phụ trách **Nghiệm thu QC 5**; kiểm chéo `K2` ở `L2` và `K1` ở `L3` (vòng 1), đổi sang `K1` ở `L2` và `K2` ở `L3` (vòng 2); người review manual task 46.
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html), [CP.md](../CP.md) và hồ sơ thực hành trong `ket-qua/`.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp bị quay ngược đầu (`E1`) nếu mũi tên `+X` chỉ về phía cụm đèn hậu đỏ; chỉ đảo hướng khi camera xác nhận | Xe đen lộ cụm đèn hậu đỏ và biển số ở phía đuôi. Trục dài của cụm LiDAR giống nhau ở hai chiều nên không tự cho biết đâu là đầu, đâu là đuôi | Giữ tâm và kích thước, chỉ xoay `yaw` sau khi đối chiếu camera và hướng các xe cùng làn. Nếu vẫn không chắc, ghi ca chờ phân xử, không lật theo trục PCA |
| Sơ đồ · Đáy hộp | Khe hở dưới đáy là lỗi đáy `E2`; hạ nguyên hộp, không kéo riêng cạnh đáy | Hộp sai giữ nguyên chiều cao `h` nhưng bị nâng cả khung, đáy không chạm mặt nền | Hạ cả hộp dọc trục `z`, rồi kiểm lại chiều cao và đáy ở góc Side/Front, kiểm nền hai phía |
| Sơ đồ · Kích thước và tâm | Khung cắt hụt thân xe là `E3`; khung đủ kích thước nhưng trượt khỏi thân xe là `E7` | Khung giữa giữ tâm nhưng cắt hụt hai đầu thân. Khung phải giữ kích thước nhưng không bao quanh tâm vật. Đầu xe đen bị xe xanh che một phần | Nới cạnh thiếu cho `E3`; dời cả khung về tâm cụm điểm cho `E7`. Với phần bị che, dùng thêm camera hoặc BEV. Căn tâm trước rồi mới kiểm `l/w/h` |
| Ảnh Hội An | `Pedestrian` (người áo tím) | Hai tay giữ ghi-đông, chân chạm mặt đường, không ngồi trên yên nên là người dắt xe | Nếu phóng to thấy ngồi trên yên hoặc đang điều khiển thì đổi sang `Cyclist`; thiếu bằng chứng thì ghi chờ phân xử |
| Lô A | **Release** | 60 cuboid có `3/60 = 5%` lỗi chính, không có lỗi nặng hoặc ca chờ, đã quét đủ frame | Đủ điều kiện giao lô theo thứ tự quyết định của QC5. Ngoài hồ sơ thực tế, chỉ ghi Release sau khi mẫu và frame quét đã được xác minh |
| Lô B | **Rework** | Một người ở 22 m chưa có hộp là `E5` nặng trong phạm vi `≤ 30 m` | Tạo hộp tại vị trí thiếu, rà các frame tương tự rồi lấy mẫu QC5 lại |
| Lô C | **Hold** | Vật nghi bỏ sót chưa đủ bằng chứng là thuộc phạm vi gán hay thực sự thiếu hộp | Ghi frame và vị trí, mở thêm camera hoặc cụm điểm LiDAR; chỉ chuyển Rework sau khi xác nhận `E5` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

- **Điểm yếu có số của tôi là E3.** Ở L4 vòng 1, audit nguồn T gắn mã của tôi có 8 dòng: E3 = 5 và E8 = 3. Chỉ số E3 là `5/128×10 = 0.3906` lỗi/10 hộp T trong 50 m. Hành động: đối chiếu cả ba chiều với cụm điểm/camera, kiểm nền hai phía, dùng cờ script để chọn ca rồi phân xử theo bằng chứng. Mục tiêu đề xuất giảm 50% là `≤ 0.1953/10 hộp`. Chưa có số r2 theo cùng định nghĩa và mẫu số nên mức đạt giữ `null`; không đặt lại mục tiêu sau khi đã thấy kết quả.
- **Điều tôi rút ra từ review cuối:** PCA không phân biệt đầu/đuôi; median điểm bề mặt không phải tâm vật; vật bị che có thể ít điểm nhưng vẫn thật; sau khi xóa hộp cần quét lại vùng chưa có hộp (`E5`).
- **Điều còn phân vân:** ca người cạnh xe hai bánh. Chỉ chọn `Cyclist` khi thấy tư thế ngồi hoặc bằng chứng điều khiển rõ, còn lại ghi chờ phân xử. Ngoài ra, các số 0 lỗi/chờ ở QC cuối là "không còn phát hiện được người kiểm báo", không phải độ chính xác Gold 100%.


## Kết quả cuối - 11/12/2026

| Chỉ số phần L4 | Kết quả |
| --- | --- |
| Prelabel r0 / r1 K2 / r2 K2 | 150 / 128 / 129 hộp |
| Manual v4 / trong 50 m | 78 / 78 hộp |
| E3 nguồn T vòng 1 /10 hộp T | 5/128×10 = 0.3906 |
| Mục tiêu E3 đề xuất trước r2 /10 hộp | ≤0.1953 |
| E3 r2 tương đương / mức đạt mục tiêu | null / chưa đo |
| Tổng nhóm / trong 50 m | 407 hộp / 30 frame; 405 hộp trong 50 m |
| Mẫu QC / frame khó / quét E5 | 60 hộp (12/L, seed 42) / 15 hộp / 5 frame |
| Verdict cuối | **Release theo xác nhận Nguyễn Hải Đăng** |

Nguồn: [số liệu cuối](../ket-qua/final_lab_summary.json), [mẫu QC](../ket-qua/manual_v4_qc_freeze.json), [quyết định](../ket-qua/decision.md).
