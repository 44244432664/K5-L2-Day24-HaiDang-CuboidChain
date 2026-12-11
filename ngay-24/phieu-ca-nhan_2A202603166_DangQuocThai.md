# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603166` — Đặng Quốc Thái
- **Vai trò trong lab:** tác giả phần việc `L2`; kiểm `K1` cho `L1` vòng 1, `K2` cho `L5` vòng 1; kiểm `K1` cho `L5` và `K2` cho `L1` vòng 2
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html), [TEAM.md](../TEAM.md) và [hồ sơ thực hành](../ket-qua/)

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý. Có thể ghi trên giấy hoặc lưu phiếu PDF trực tiếp từ bài bằng ảnh.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp đang quay ngược đầu xe; cần quay lại hướng đầu. | Cụm đèn đỏ lộ ra ở phía đuôi xe đen, trong khi mũi tên của hộp sai lại chỉ về cụm đèn đó. | Giữ tâm và kích thước nếu vẫn khớp; xác nhận hướng đầu bằng camera rồi quay lại hướng trước. |
| Sơ đồ · Đáy hộp | Hộp đang lơ lửng; cần hạ cả hộp để đáy chạm mặt đường. | Hộp sai giữ nguyên chiều cao nhưng có khe hở dưới đáy, trong khi bánh xe chạm nền. | Kiểm góc bên và cụm điểm trước mặt đường; hạ toàn bộ hộp, không kéo riêng cạnh đáy. |
| Sơ đồ · Kích thước và tâm | Hộp ở giữa cần nới cạnh; hộp lệch tâm cần dời cả hộp về tâm vật. | Hộp quá nhỏ giữ tâm đúng nhưng cắt vào hai đầu thân xe; hộp lệch tâm trượt sang trên và sang phải nhưng vẫn giữ kích thước đúng. | Dùng góc nhìn khác hoặc cụm điểm để kiểm phần bị xe xanh che, sau đó điều chỉnh kích thước hoặc tâm theo bằng chứng. |
| Ảnh Hội An | Gán **người đi bộ (Pedestrian)** cho người áo tím. | Người đứng cạnh xe đạp, một chân ở mặt đường và tay đang cầm tay lái; người này chưa ngồi điều khiển xe. | Nếu tư thế hoặc phần mặt đường bị che, chờ kiểm góc ảnh khác; nếu cần, xem một góc nhìn thấy chân và tay lái rõ hơn. |
| Lô A | **Release - Giao lô.** | Đã quét đủ frame đã chọn; không phát hiện E5, không còn ca chờ; tỷ lệ 3/60 = 5%. | Không cần rework thêm; lưu kết quả kiểm đủ và ký giao lô. |
| Lô B | **Rework - Sửa và kiểm lại.** | Có một người ở khoảng 22 m nhưng chưa có hộp, đây là E5 và lỗi nặng trong phạm vi ≤30 m. | Tạo/tô lại hộp cho vật, rà các ca tương tự rồi kiểm lại toàn bộ lô. |
| Lô C | **Hold - Chờ kiểm.** | Có vật nghi bị bỏ sót nhưng ảnh hiện tại chưa đủ để xác định vật thuộc phạm vi gán; chưa có căn cứ rework khác. | Ghi mã frame và vị trí nghi thiếu, lấy góc camera khác hoặc cụm điểm đủ để xác nhận vật rồi mới quyết định rework/release. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

Tôi phân biệt rõ ba nhóm thay đổi: quay hộp, hạ nguyên hộp, nới cạnh hoặc dời cả hộp theo vị trí tâm. Với ảnh Hội An tôi ban đầu cần dừng ở quyết định “Pedestrian” chỉ sau khi xác nhận người áo tím đang đứng dắt xe chứ chưa ngồi điều khiển; còn phân vân là nếu có góc khác có thể nhìn rõ tư thế và chân hơn.

## Kết quả cuối - 11/12/2026

| Chỉ số phần L2 | Kết quả |
| --- | --- |
| Prelabel r0 / r1 K2 / r2 K2 | 208 / 157 / 157 hộp |
| Manual v4 / trong 50 m | 72 / 71 hộp |
| E3 nguồn T vòng 1 /10 hộp T | 4/157×10 = 0.2548 |
| Mục tiêu E3 đề xuất trước r2 /10 hộp | ≤0.1274 |
| E3 r2 tương đương / mức đạt mục tiêu | null / chưa đo |
| Tổng nhóm / trong 50 m | 407 hộp / 30 frame; 405 hộp trong 50 m |
| Mẫu QC / frame khó / quét E5 | 60 hộp (12/L, seed 42) / 15 hộp / 5 frame |
| Verdict cuối | **Release theo xác nhận Nguyễn Hải Đăng** |

Nguồn: [số liệu cuối](../ket-qua/final_lab_summary.json), [mẫu QC](../ket-qua/manual_v4_qc_freeze.json), [quyết định](../ket-qua/decision.md).
