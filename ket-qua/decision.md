# Biên bản quyết định lô QC 5 · Nhóm Nhom42

- **Mã lô & nhóm:** `NHOM42-DAY24-V1` (Lớp L2A ca sáng · 30 frame: `sequence_01..05`, `SEED=42` của nhóm)
- **Task / Job CVAT local & manifest:** `tasks/57..61` (`jobs/60..64`), `ket-qua/task_inventory.csv`, `ket-qua/frame_difficulty.csv` (`532` cuboid trong bộ `v1`, gồm **`531` cuboid** trong `<= 50 m`)
- **Mốc khóa bộ `v1` trước QC 5 (`HEAD` cơ sở nhánh `CQL` = `27ee251` + `SHA-256` bộ tệp đã khóa):**
  - `ket-qua/schedule_r2.csv`: `693ad98e44f72e9efe439ce07e1a643dc13815299341c172d71434f087cecad1`
  - `ket-qua/guideline_v1.md`: `65efc304f286a7d092ed8cdd934ef942405fb50696a260e735f8225151960514`
  - `ket-qua/snapshots/r2_L1_K2.csv`: `51dd698945a7d5dcabb2b216d65ecd194b4f273e604b5ff6808401a2e6330445` (`124` hộp; `123` trong `50 m`)
  - `ket-qua/snapshots/r2_L2_K2.csv`: `d7149aca4802d35eb9a6edc107a80c964a58f6f6fccb289cc3b3fdba313c4fc9` (`101` hộp)
  - `ket-qua/snapshots/r2_L3_K2.csv`: `fa020e226880ca26435f1a45005e512e3a3a3be22ee4eb25276a1f85de1bb937` (`103` hộp)
  - `ket-qua/snapshots/r2_L4_K2.csv`: `2b8402181873fe5726ba0eacdc6178e7824a10cfac2d21a9bce2ffd43f02df25` (`98` hộp)
  - `ket-qua/snapshots/r2_L5_K2.csv`: `8837081f4bac761ec915363f621cdc21f326f6efcaa5ff204cabdb8133695951` (`106` hộp)
- **Phiên bản guideline đang áp dụng:** `guideline_v1.md` (giữ nguyên tiêu chí quy tắc `v0` do `ĐX-01..ĐX-04` trong `ket-qua/cr_form.csv` đều đang `cho_duyet`)
- **Người phụ trách nghiệm thu QC 5 & thời điểm:** `2A202603190 — Nguyễn Hải Đăng` (cùng đối chiếu kỹ thuật với `2A202603050 — Cao Quang Linh`), `2026-12-10 · 12:35 UTC+7`
- **Đã đối chiếu đúng phiên bản `v1` và phạm vi `<= 50 m` cho mọi phát hiện:** **Có (`yes`)**

---

## 1. Kết luận chính thức (theo đúng thứ tự luật mục 8.5 & `docs/qc5.html`)

> **QUYẾT ĐỊNH LÔ: `Rework`** — *Đã xác minh lỗi nặng trong phạm vi (có đồng thời `1` lỗi nặng trong mẫu cuboid và `1` phát hiện `E5` nặng ở lượt quét frame; ngoài ra tỷ lệ lỗi chính trong mẫu cuboid đạt `6/60 = 10,0% > 5%`).*

- **Dòng kết quả khớp `docs/qc5.html`:**
  `Rework · Đã xác minh lỗi nặng trong phạm vi. Lỗi chính trong mẫu: 6/60 (10.0%; khoảng tin cậy Wilson 95%: 4.7–20.1%). Frame có E5 xác minh: 1/6 frame đã quét.`
- **Đánh giá từng bước quyết định mục 8.5 (tính trên dữ liệu thật, không chỉnh sửa `v1` sau khi khóa):**
  1. **Phạm vi & phiên bản lô:** Đạt — khóa `7` tệp `v1` bằng `SHA-256`, toàn bộ `60` cuboid nằm trong `<= 50 m` và khớp ID/tọa độ `r2_L1..L5_K2.csv`.
  2. **Lỗi nặng trong mẫu hoặc `E5` nặng khi quét:** **KHÔNG ĐẠT → `Rework`** — có **`1` lỗi nặng** trong mẫu (`QC-05` tại `L1 s01f52 #6604`: `E4` nặng `Pedestrian ↔ Cyclist`) và **`1` `E5` nặng** khi quét (`F-02` tại `L1 s04f23`: SUV xám/đen ở `26,36 m <= 30 m`).
  3. **Tính nhất quán số liệu:** Đạt (`1 + 6 + 1 + 2 + 50 = 60`; `0` dòng trùng ID; đủ bằng chứng & `Rule ID` ở `qc5.csv` và `qc5-frames.csv`).
  4. **Hạn ngạch mẫu cuboid (`SEED=42` phân tầng):** Đạt — **`60`** cuboid duy nhất (`>= 60`), tối thiểu **`12`** mỗi phần việc (`>= 10`: `L1..L5` đều `12`), **`18`** cuboid trong 5 frame khó `s04f23, s04f38, s04f46, s05f42, s05f07` (`>= 6`), **`3`** `Truck/Bus` (`2 Truck + 1 Bus >= 1`), **`25`** cuboid trong dải `>30–50 m`.
  5. **Tỷ lệ lỗi chính trong mẫu:** **KHÔNG ĐẠT (`10.0% > 5,0%`)** — **`6/60`** lỗi chính (ngưỡng đạt là `<= 3/60`).
  6. **Quét frame & ca chờ phân xử:** Danh sách chốt trước **`6` frame** (`>= 1` mỗi `L`) đã quét **`6/6`**. Ghi nhận **`2` ca chờ phân xử (`ambiguous_pending=yes`)** liên quan đề xuất `ĐX-01` (`cho_duyet`) tại vỉa hè nâng cao (`QC-40`, `QC-49`), chưa đóng thành `Hold` vì bước 2 đã kích hoạt `Rework`.

---

## 2. Tổng hợp số liệu từ `ket-qua/qc5.csv` và `ket-qua/qc5-frames.csv`

| Hạng mục kiểm (`QC 5`) | Chỉ tiêu yêu cầu | Thực đo ở `v1` | Trạng thái |
| --- | --- | ---: | --- |
| Tổng cuboid mẫu duy nhất (`<= 50 m`, `SEED=42`) | `>= 60` | **`60`** (`L1..L5`: `12` mỗi phần) | Đạt |
| Số cuboid ít nhất ở 1 phần (`minPart`) | `>= 10` | **`12`** | Đạt |
| Số cuboid ở 5 frame khó | `>= 6` | **`18`** (`s04f23..s05f07`) | Đạt |
| Phủ `Truck`/`Bus` & dải `>30–50 m` | Có | **`3`** (`2 Truck, 1 Bus`) & **`25`** hộp `>30–50 m` | Đạt |
| Lỗi nặng (`muc = nang`) trong mẫu | `0` | **`1`** (`QC-05`: `E4` nặng) | **Vượt (`Rework`)** |
| Lỗi chính (`muc = chinh`) trong mẫu | `<= 3/60` (`5,0%`) | **`6/60` (`10.0%`)** | **Vượt (`Rework`)** |
| Lỗi nhẹ (`muc = nhe`) trong mẫu | Ghi nhận | **`1`** (`QC-45`: `E8` nhẹ) | Ghi nhận |
| Ca chờ phân xử (`ambiguous_pending = yes`) | `0` để Release | **`2`** (`QC-40`, `QC-49`, `ĐX-01`) | Chờ duyệt CR |
| Frame trong danh sách quét / đã quét | `>= 5` (`>= 1/L`), đủ `100%` | **`6 / 6`** (`s02f46, s04f23, s02f50, s04f46, s01f33, s05f56`) | Đạt |
| Frame có `E5` xác minh / số ca `E5` | Báo riêng | **`1/6` frame** (`s04f23`: **`1` `E5` nặng** `26,36 m`, **`1` `E5` chính** `39,54 m`) | **Vượt (`Rework`)** |

---

## 3. Danh sách phát hiện cụ thể & kế hoạch xử lý nếu thực hiện Rework

1. **Lỗi nặng (`Rework` bắt buộc):**
   - `QC-05` (`L1 s01f52 #6604`, `d=30,94 m`): ảnh `cam03/cam01` cho thấy người đang ngồi lái xe máy điện (có đèn hậu đỏ dưới yên) chạy trong làn xe đạp → sửa lớp từ `Pedestrian` sang `Cyclist` (`E4` nặng, `R-NHOM42-07`).
   - `F-02` (`L1 s04f23`, `cam08`, `d_med=26,36 m <= 30 m`): SUV xám/đen nằm giữa `#6713` và `#6717` có `25` điểm LiDAR nhưng bị thiếu nhãn → thêm cuboid `Car` (`E5` nặng, `R-NHOM42-08`).
2. **Lỗi chính (`6` ca mẫu + `1` `E5` chính quét frame):**
   - `4` hộp ma `E6` cần xóa: `QC-23` (`L2 s05f24 #6942`, `Car` chụp vào hàng rào + xe đạp đỗ), `QC-41` (`L4 s03f11 #7212`, `Car` ma đè lên 2 người trên bồn hoa `#7203`), `QC-48` (`L4 s05f42 #7267`, `Car` chụp vào xe đạp/bụi cây ở `24,88 m` bị xe trắng foreground `~8 m` chồng tia ở `cam08`), `QC-60` (`L5 s05f07 #7430`, `Cyclist` chụp vào cột đèn LED trên vỉa hè).
   - `1` ca sai lớp `E4` chính: `QC-47` (`L4 s05f42 #7265`) → đổi `Car` thành `Cyclist` + thu gọn kích thước (người đi xe máy điện cạnh hàng rào trắng ở `cam07/cam08`).
   - `1` ca sai đáy `E2` chính: `QC-25` (`L3 s01f24 #6969`, `cam06`) → hạ đáy hộp xuống mặt đường `~-2,28 m` (`dz=+0,36 m > 0,30 m`).
   - `1` `E5` chính: `F-03` (`L1 s04f23`, `cam09`, `d_med=39,54 m`) → bổ sung cuboid `Car` cho sedan BMW trắng sau `#7475`.
3. **Lỗi nhẹ (`1` ca) & ca chờ phân xử CR (`2` ca):**
   - `QC-45` (`L4 s04f53 #7249`): bật `occluded=1` vì bạt xanh che ~70% thân xe ở `cam07` (`E8` nhẹ).
   - `QC-40` (`L4 s03f11 #7203`) & `QC-49` (`L5 s01f43 #7292`): xin Coach phê duyệt `ĐX-01` trên `ket-qua/cr_form.csv` về tham chiếu mặt nền hẹp `<= 1,5 m` cho vỉa hè nâng cao để phân xử dứt điểm các ca có `dz_4m > 0,30 m` nhưng `dz_1,5m ~ 0,00–0,19 m`.

> [!IMPORTANT]
> **Giữ nguyên bộ `v1` đã khóa theo `SUBMISSION.md`:** Toàn bộ tập `ket-qua/snapshots/r2_L1..L5_K2.csv` (`532` hộp) được giữ nguyên không sửa đổi sau khi khóa QC 5 để phục vụ Coach chấm đối chiếu Gold ở bước tiếp theo (`CP09`) và thảo luận tình huống trả lô (`Rework`) khi trình bày.
