# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603171` — Đặng Minh Quân (Nhóm Nhom42 · phần việc L3, người phụ trách sprint script)
- **Tài liệu nguồn:** bài bằng ảnh `docs/lab/nhap-mon-day-24.html` (ảnh bãi xe `bai-xe.jpg`, ảnh Hội An `hoi-an.jpg`, ba sơ đồ hình học trong `docs/assets/nhap-mon/`); số liệu L3 tham chiếu từ `ket-qua/audit_log_r1.csv`.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp quay ngược đầu khi mũi tên `+X` chỉ về phía cụm đèn hậu đỏ; đây là lỗi hướng `E1`. Nếu tâm và kích thước không sai thì giữ nguyên, chỉ xoay lại `yaw`. | Trong ảnh bãi xe, xe đen để lộ cụm đèn hậu và phần đuôi ở một phía, đầu xe khuất về hàng xe bên trái. Đèn hậu đỏ là dấu hiệu chắc chắn của đuôi xe; trục dài của cụm điểm đứng yên ở cả hai chiều nên không tự xác định được đầu hay đuôi. | Đối chiếu camera và hướng các xe cùng làn trước khi lưu; nếu chỉ thấy trục dài điểm thì ghi ca chờ phân xử, không lật bừa. Ở L3 vòng 1, các ca đảo đầu 180° đã được sửa theo xe cùng làn: `s03f00 #7033` (90°→270°), `s03f00 #7035` (271°→91°), `s03f59 #7049` (272°→92°). |
| Sơ đồ · Đáy hộp | Hộp sai bị nâng nguyên khối, đáy tách khỏi mặt đường; phải hạ cả hộp để đáy chạm nền (`E2`), kéo riêng cạnh đáy sẽ làm tăng chiều cao `h` sai lệch. | Ở sơ đồ `day-hop.png`, khung sai giữ nguyên `h` nhưng để lại khe hở dưới lốp so với đường ngang mặt đường; điểm chạm nền quan sát ở góc bên. | Hạ dọc trục `z` cho cả hộp, kiểm nền bằng Side view và cụm điểm; nếu lệch đáy 0.20–0.30 m thì ghi chú cần chỉnh, chỉ lệch `> 0.30 m` mới ghi `E2` chính. |
| Sơ đồ · Kích thước và tâm | Hai loại lỗi cần tách biệt: khung cắt hụt thân xe dù tâm đúng → nới cạnh (`E3`); khung đủ kích thước nhưng trượt khỏi thân → dời cả hộp về tâm (`E7`). | Sơ đồ `kich-thuoc-va-tam.png`: một khung hụt hai đầu thân, khung còn lại dịch chéo lên trên phải. Trong ảnh bãi xe, đầu xe đen bị xe xanh phía trước che một phần nên một phần cạnh không nhìn trực tiếp được. | Lấy góc cam khác hoặc cụm điểm LiDAR để nội suy phần bị che; căn tâm trước rồi mới kiểm `l/w/h` so dải tham chiếu. Tham chiếu L3: `s03f00 #7048` chỉ 51 điểm, tâm lệch 0.95 m (BEV-IoU 0.64); `s03f00 #7037` Truck nới kích thước 4.21×1.68×1.57 → 4.80×1.85×1.80. |
| Ảnh Hội An | `Pedestrian` (người đi bộ), không gán Cyclist. | Người áo tím giữ tay lái xe đạp nhưng chân đặt trên mặt đường và đứng bên xe, không ngồi lên yên; quy ước lab chỉ gọi Cyclist khi người đó ngồi trên xe và đang điều khiển. | Nếu chân hoặc yên bị che mà thiếu bằng chứng thì chuyển chờ kiểm thêm; xin một góc bên thấp để xác nhận tư thế. Ranh giới này dễ nhầm ở xa, cần zoom rõ tư thế chân/yên trước khi chốt nhãn. |
| Lô A | **`Release`** (Giao lô). | Đủ 60 mẫu hộp, `3/60 = 5%` lỗi chính, `0` lỗi nặng; đã quét đủ danh sách frame, không phát hiện `E5` và không còn ca chờ phân xử. | Đủ điều kiện ký giao lô theo thứ tự quyết định ở mục `8.5`. |
| Lô B | **`Rework`** (Sửa và kiểm lại). | Lượt quét xác minh thấy một người ở `22 m` chưa có hộp; đây là `E5` đã xác minh ở `≤ 30 m`, tính là lỗi nặng kể cả khi tìm ra ngoài mẫu hộp. | Bổ sung hộp cho vật đó, rà các vật nhỏ/xa gần đó; sau khi sửa xong lấy mẫu QC5 lại trước khi giao lô. |
| Lô C | **`Hold`** (Chờ kiểm). | Có một vật nghi bỏ sót, nhưng ảnh hiện có chưa đủ căn cứ để xác minh vật thuộc phạm vi gán; chưa có căn cứ `Rework` khác. | Ghi mã frame và vị trí nghi thiếu; mở thêm góc camera hoặc cụm điểm LiDAR tại vị trí đó trước khi chốt quyết định. |

## Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu

- **Điều đã đổi:** Tôi trước đây có xu hướng chỉnh nhanh một mặt hộp hoặc chỉ nhìn một góc camera gần. Sau khi đối chiếu sơ đồ đáy và ảnh bãi xe, khi sửa đáy phải hạ cả hộp (giữ đúng `h`) thay vì kéo cạnh đáy; khi sửa kích thước/tâm thì tách rõ lỗi nới cạnh (`E3`) với lỗi dời tâm (`E7`), không gộp hai loại lỗi vào một thao tác.
- **Đối chiếu với phần việc L3 vòng 1:** L3 có 79 dòng audit, nhóm chủ đạo là `E8` che khuất (52 ca) và `E7` tâm (11 ca), tiếp theo `E3` (11 ca), `E1` (4 ca), `E4` (1 ca). Phần lớn `E8` là hộp xe sau hoặc kề xe trong hàng đợi bị che 100% góc nhìn theo camera (ví dụ `s01f24 #6969` bị `#6970` che), trong khi BEV lại không thấy sự kề cận này. Ca `E4` duy nhất là `s05f30 #7110`, sửa Car→Truck theo YOLOWorld cam01 (IoU 0.66).
- **Điều còn phân vân:** Với vật bị che một phần mà cụm điểm chỉ thấy một đoạn, chưa rõ ngưỡng nào thì đủ tin để chốt kích thước và tâm; đây cũng là chỗ luật script vòng 1 bắt `E8` và `E1` còn yếu. Vì vậy vòng 2 cần đối chiếu camera và hướng xe cùng làn, thay vì chỉ dựa vị trí trong BEV.

## Kết quả cuối - 11/12/2026

| Chỉ số phần L3 | Kết quả |
| --- | --- |
| Prelabel r0 / r1 K2 / r2 K2 | 163 / 140 / 140 hộp |
| Manual v4 / trong 50 m | 84 / 84 hộp |
| E3 nguồn T vòng 1 /10 hộp T | 2/140×10 = 0.1429 |
| Mục tiêu E3 đề xuất trước r2 /10 hộp | ≤0.0714 |
| E3 r2 tương đương / mức đạt mục tiêu | null / chưa đo |
| Tổng nhóm / trong 50 m | 407 hộp / 30 frame; 405 hộp trong 50 m |
| Mẫu QC / frame khó / quét E5 | 60 hộp (12/L, seed 42) / 15 hộp / 5 frame |
| Verdict cuối | **Release theo xác nhận Nguyễn Hải Đăng** |

Nguồn: [số liệu cuối](../ket-qua/final_lab_summary.json), [mẫu QC](../ket-qua/manual_v4_qc_freeze.json), [quyết định](../ket-qua/decision.md).
