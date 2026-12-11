# Phiếu tự kiểm cá nhân · Day 24

- **Thành viên thực hiện:** `2A202603050` — Cao Quang Linh
- **Vai trò trong lab:** tác giả phần việc `L1` (task `57`: `s01f01 s01f52 s02f46 s03f33 s04f23 s05f19`); phụ trách **Guideline và mã lỗi**; kiểm chéo `K1` ở `L5` và `K2` ở `L4` (vòng 1), đổi sang `K1` ở `L4` và `K2` ở `L5` (vòng 2).
- **Tài liệu nguồn:** [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html), [CP.md](../CP.md) và hồ sơ thực hành trong `ket-qua/`.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Lỗi ngược đầu `E1` nặng nếu mũi tên `+X` chỉ về phía cụm đèn hậu đỏ; cần camera xác nhận trước khi đảo đầu | Xe đen ở giữa lộ rõ cụm đèn hậu đỏ và biển số vàng quay sang phải ra lối đi; nếu chỉ nhìn trục dài cụm LiDAR (hoặc PCA ở `R_AXIS`) thì chưa phân biệt được đầu/đuôi như ca `CR-03` (`s01f01 #7468`) | Giữ tâm và kích thước nếu đã khớp; đối chiếu camera (đèn hậu, kính chắn gió) và xe cùng làn rồi mới xoay `yaw` 180°, thiếu bằng chứng thì chuyển chờ phân xử |
| Sơ đồ · Đáy hộp | Khe hở dưới đáy là lỗi đáy `E2` (chính nếu lệch `> 0,30 m`), không kéo riêng mặt đáy | Hộp sai trong `day-hop.png` giữ nguyên chiều cao `h` nhưng nâng toàn bộ khung lên so với đường nền mặt đường; cần tránh nhầm ở vỉa hè/mặt dốc như ca biên `s04f38 #6933` (`CR-02`) | Hạ đồng thời cả hộp dọc trục `z` để đáy chạm nền đúng vị trí lốp chạm gạch; kiểm nền hai phía ở `Side/Front` trước khi sửa, không kéo riêng cạnh đáy làm tăng `h` |
| Sơ đồ · Kích thước và tâm | Khung giữa sai kích thước (`E3`); khung phải sai tâm (`E7`) | Ở `kich-thuoc-va-tam.png`, khung giữa giữ tâm nhưng cắt hụt hai đầu thân xe; khung phải giữ kích thước nhưng dời khỏi tâm. Trong `bai-xe.jpg`, đầu xe đen bị xe van xanh phía trước che một phần | Nới cạnh thiếu cho `E3` (`R-NHOM42-06`); dời nguyên cả khung cho `E7`; kết hợp góc camera khác và cụm điểm `BEV` cho phần đầu bị che (`R-NHOM42-01`) |
| Ảnh Hội An | Đối chiếu hiện tại: người mặc áo tím là `Pedestrian` | Hai tay cầm ghi-đông xe đạp chở hàng nhưng cả hai bàn chân đi dép đỏ đều chạm mặt đường, không ngồi lên yên; khác hẳn hai người ngồi lái xe phía sau bên phải | Nếu góc chính bị vật khác che chân hoặc tư thế ngồi, mở thêm góc camera ngang thấp hoặc trước/sau; thiếu bằng chứng thì ghi `chờ kiểm thêm` trước khi chọn `Cyclist` |
| Lô A | Theo tình huống bài mẫu: **Release** | Đủ `60` mẫu hộp (`3/60 = 5%` lỗi chính, `0` lỗi nặng, `0` ca chờ) và đã quét đủ danh sách frame không có `E5` | Theo hồ sơ thực tế trên `main`, chỉ ký `Release` khi `60` hộp mẫu và `5` frame quét được xác minh xong; hiện hồ sơ đang giữ **Hold** |
| Lô B | Theo tình huống bài mẫu: **Rework** | Mẫu hộp `3/60 = 5%` nhưng lượt quét frame xác minh `1` người ở `22 m` (`<= 30 m`) chưa có hộp — đây là `E5` nặng theo mục `8.5` | Bổ sung hộp đúng vị trí, kiểm lại các frame tương tự rồi lấy mẫu QC 5 lại (tương tự việc phát hiện thêm `Bus` `E5` ở `L4 s05f42` ở `20,77 m` trong vòng 2) |
| Lô C | Theo tình huống bài mẫu: **Hold** | Có `1` vật nghi bỏ sót nhưng ảnh hiện có chưa đủ chứng minh thuộc phạm vi gán hay đủ điểm, chưa có căn cứ `Rework` khác | Giữ **Hold**; ghi rõ frame/vị trí nghi thiếu, lấy thêm góc camera hoặc cụm điểm LiDAR trước khi quyết định lại |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

- **Đối chiếu trực tiếp vai trò cá nhân (`2A202603050`) theo số liệu thực trên nhánh `main`:** ở phần việc `L1` (vai `T`), từ **`194`** hộp `r0_L1.csv` còn **`163`** hộp ở `r1_L1_K2.csv` (`prelabel.py cost`: `kept=109, edited=34, deleted=51, added=20`, `chi_phi_sua = 52,3`, `tiet_kiem = 0,679`) và giữ nguyên **`163`** hộp ở `r2_L1_K2.csv` (`v1` toàn lô tăng `731 -> 732` nhờ bổ sung `1` `Bus` `E5` ở `L4 s05f42` tại `20,77 m` ở lượt `K1` vòng 2 gắn với vai `2A202603050`, trong đó `731` hộp thuộc `<= 50 m`). Trong `431` dòng `audit_log_r1.csv`, `L1` có **`108`** dòng (`103` lượt 2, `5` lượt 3; nguồn `PL=91`, `T=17`; gồm `56 E8, 28 E3, 19 E7, 4 E1, 1 E4`), với điểm yếu chính của tác giả `T` là `E3` (`11/17` lỗi `T` = `0,6748` lỗi/10 hộp tại `v0`, mục tiêu đề xuất `<= 0,3374`); đồng thời mã `2A202603050` gắn với **`85`** dòng kiểm ở vòng 1 (`82` dòng lượt 2 ở `L5` gồm `47 E8, 18 E7, 17 E3` còn lọt `2 E1`, và `3` dòng `E1` lượt 3 ở `L4`) cùng `1` dòng bổ sung `Bus` ở vòng 2.
- **Điều thay đổi và điểm còn phân vân khi phụ trách Guideline (`CR-01..CR-03`) & QC:** qua `script_report.md` (vòng 1 khớp `76/431 = 17,63%`, gồm các ca ở `L1` như `s01f52 #6604` `E3/R_SIZE`, `s01f01 #6572` `E7/R_CENTER`; vòng 2 sinh `1.259` cờ với `recall = null`) và tình trạng thực tế của nhóm (`CR-01..CR-03` trong `cr_form.csv` đều đang `cho_duyet` nên `guideline_v1.md` giữ nguyên quy tắc `v0`; `member_report_v1.md` để `null` mục tiêu vòng 2; `gold_report.md` để `null/chưa đo` vì Coach không cấp Gold), tôi bỏ thói quen coi `R_AXIS`/cờ script hay hỗ trợ lớp `camera_second_opinion` (`150/400`) là đủ xác nhận đúng hình học, thay vào đó ưu tiên chốt đủ bằng chứng camera + nền hai phía trước khi sửa đáy hoặc đảo đầu. Phần còn phân vân lớn nhất là `60/60` hộp ở `qc5.csv` (`12/L`, `SEED=42`, `13` hộp frame khó) và `5/5` frame trong `qc5-frames.csv` (`s04f23, s04f38, s04f46, s05f42, s05f07`) đều đang ở trạng thái **`cho_phan_xu` (`ambiguous_pending=yes`)** chưa kiểm xác minh bởi người kiểm độc lập, nên quyết định thực tế của lô trong `decision.md` bắt buộc giữ **`HOLD`** thay vì vội kết luận `Release` hay `Rework`.

## Kết quả cuối - 11/12/2026

| Chỉ số phần L1 | Kết quả |
| --- | --- |
| Prelabel r0 / r1 K2 / r2 K2 | 194 / 163 / 163 hộp |
| Manual v4 / trong 50 m | 92 / 91 hộp |
| E3 nguồn T vòng 1 /10 hộp T | 11/163×10 = 0.6748 |
| Mục tiêu E3 đề xuất trước r2 /10 hộp | ≤0.3374 |
| E3 r2 tương đương / mức đạt mục tiêu | null / chưa đo |
| Tổng nhóm / trong 50 m | 407 hộp / 30 frame; 405 hộp trong 50 m |
| Mẫu QC / frame khó / quét E5 | 60 hộp (12/L, seed 42) / 15 hộp / 5 frame |
| Verdict cuối | **Release theo xác nhận Nguyễn Hải Đăng** |

Nguồn: [số liệu cuối](../ket-qua/final_lab_summary.json), [mẫu QC](../ket-qua/manual_v4_qc_freeze.json), [quyết định](../ket-qua/decision.md).
