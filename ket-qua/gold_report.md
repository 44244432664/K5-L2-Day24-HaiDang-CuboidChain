# Báo cáo đối chiếu Gold và tổng kết chuyển tiếp · Nhóm Nhom42

> [!IMPORTANT]
> **Trạng thái đối chiếu Gold (`CP09`):** **Chưa có bảng số liệu Gold ẩn do Coach công bố trong phiên này (`null / chờ Coach chiếu ở T8`).** Theo đúng quy định tại `CP.md`, `SUBMISSION.md` và `RUBRIC.md`, nhóm **không tự điền số F1, số ca ngược đầu, sai số đáy/kích thước hay chỉ số chuyển tiếp trước khi Coach công bố**, và **không đọc hoặc sử dụng tệp Gold từ nguồn ngoài buổi**. Báo cáo dưới đây khóa nguyên trạng bộ `v1` dùng cho Gold, dựng sẵn biểu mẫu đối chiếu để điền ngay khi Coach chiếu bảng kết quả, và tổng hợp 3 nhận xét có số liệu từ chính chuỗi dữ liệu kiểm chứng của nhóm (`r0`, `audit_log_r1/r2`, `qc5.csv`, `qc5-frames.csv`).

---

## 1. Bộ nhãn `v1` khóa để đối chiếu Gold & bảng kết quả chờ Coach công bố

- **Bộ snapshot đối chiếu (`v1`):** `ket-qua/snapshots/r2_L1_K2.csv`…`r2_L5_K2.csv` (`532` cuboid tổng cộng, gồm `531` trong `<= 50 m`, khóa cùng `7` mã `SHA-256` tại `ket-qua/decision.md` trước QC 5).
- **Cơ cấu lớp ở `v1`:** `Car = 404`, `Cyclist = 81`, `Pedestrian = 22`, `Truck = 17`, `Bus = 8` (`<= 30 m: 335` hộp; `>30–50 m: 196` hộp; `> 50 m: 1` hộp ở `L1 s01f52`).

### Bảng 1 · Kết quả đối chiếu Gold trên bộ `v1` (chờ Coach công bố ở `T8`)

| Chỉ số chấm theo Gold (`RUBRIC.md`) | Số hộp `v1` của nhóm | Kết quả từ bảng Gold của Coach | Ngưỡng chuẩn / quy đổi điểm (`RUBRIC.md`) |
| --- | ---: | :---: | --- |
| `F1` lớp `Car` (`BEV-IoU >= 0,50`) | `404` | `Chờ Coach công bố (null)` | F1 theo trọng số hộp Gold (`15` điểm từ `0,50` đến `0,85`) |
| `F1` lớp `Cyclist` (`BEV-IoU >= 0,50`) | `81` | `Chờ Coach công bố (null)` | F1 theo lớp nhỏ, nhạy nhầm `E4` nặng |
| `F1` lớp `Pedestrian` (`BEV-IoU >= 0,50`) | `22` | `Chờ Coach công bố (null)` | F1 theo lớp nhỏ, nhạy nhầm `E4` nặng |
| `F1` lớp `Truck` (`BEV-IoU >= 0,50`) | `17` | `Chờ Coach công bố (null)` | F1 sau tách `Car/Truck` từ `r0` (`0 Truck`) |
| `F1` lớp `Bus` (`BEV-IoU >= 0,50`) | `8` | `Chờ Coach công bố (null)` | F1 sau tách `Car/Bus` từ `r0` (`0 Bus`) |
| **F1 có trọng số theo số hộp Gold** | **`531` (`<=50 m`)** | **`Chờ Coach công bố (null)`** | Mục F1 tối đa `15` điểm |
| Số ca ngược đầu (`lệch yaw > 90°`) | — | `Chờ Coach công bố (null)` | `0/1/2/>=3` ca ứng với `4/3/1/0` điểm |
| Sai số đáy trung bình & kích thước trung bình | — | `Chờ Coach công bố (null)` | Đạt tối đa `4` điểm khi `<= 0,20 m` và `<= 15%` |
| Số cặp `E7` (`BEV-IoU ∈ [0,50; 0,70)`) | — | `Chờ Coach công bố (null)` | Tính vào F1 và ghi nhận `E7` hình học |

### Bảng 2 · Chuyển tiếp qua các lượt chuyền theo Gold (`T -> K1` và `K1 -> K2`)

| Cặp chuyển lượt | Bắt thật (`sai -> đúng`) | Gây thêm (`đúng -> sai`) | Bỏ lọt (`sai -> sai`) | Giữ đúng (`đúng -> đúng`) | Căn cứ nhật ký vòng 2 của nhóm (`audit_log_r2.csv`) |
| --- | :---: | :---: | :---: | :---: | --- |
| `T -> K1` (lượt 2) | `Chờ Coach` | `Chờ Coach` | `Chờ Coach` | `Chờ Coach` | `K1` ghi nhận sửa `58` lỗi (`26 E2, 12 E3, 12 E7, 8 E8`); audit chỉ ra `2` ca `nguon_loi=K1` |
| `K1 -> K2` (lượt 3) | `Chờ Coach` | `Chờ Coach` | `Chờ Coach` | `Chờ Coach` | `K2` ghi nhận sửa tiếp `16` lỗi (`15 E7` gồm `2` từ `K1`, cùng `1 E3` từ `PL`) |

---

## 2. Ba nhận xét có số liệu từ dữ liệu kiểm chứng nội bộ của nhóm (không thay thế kết quả Gold)

1. **Lỗi còn sót sau `v1` xác minh qua QC 5 (`qc5.csv` và `qc5-frames.csv`) — đồng thuận nhiều lượt vẫn không chứng minh hộp đúng:**
   Trên mẫu phân tầng `60` hộp (`SEED=42`) và danh sách quét `6` frame đã khóa từ chính bộ `v1`, kiểm tra trực quan 7 camera + LiDAR phát hiện **`1` lỗi nặng** (`QC-05` tại `L1 s01f52 #6604`: `Pedestrian` trên xe máy điện thay vì `Cyclist`), **`6/60` (`10,0%`) lỗi chính** (`4 E6` `#6942, #7212, #7267, #7430`; `1 E4` `#7265`; `1 E2` `#6969`), **`1` lỗi nhẹ** (`#7249 E8`), **`2` ca `ĐX-01` chờ duyệt** (`#7203`, `#7292`) và **`2` ca `E5` bỏ sót ở `L1 s04f23`** (`SUV` tại `26,36 m <= 30 m` và `BMW` tại `39,54 m`), dẫn tới quyết định lô **`Rework`**. Điều này chứng minh chỉ vì `T`, `K1`, `K2` giữ nguyên hoặc chỉnh hình học một hộp ở cả hai vòng không bảo đảm hộp đúng khi so với Gold.

2. **Thao tác kiểm dễ gây thêm lỗi (`nguon_loi = K1`) và bài học phòng tránh giữa hai vòng:**
   Ở vòng 1 (`audit_log_r1.csv`), ghi nhận **`33` ca `nguon_loi = K1`** trên `628` dòng audit (`5,3%`), chủ yếu do `K1` nới/chỉnh độ che khuất hoặc kích thước hộp ma `E6` nhưng chưa kiểm 7 camera để xóa hẳn. Sang vòng 2 (`audit_log_r2.csv`), nhờ áp cổng `ket-qua/checks.py` trước khi xuất snapshot và đổi chỗ `K1`/`K2` theo `schedule_r2.csv`, số lỗi do `K1` phát sinh giảm **`93,9%`** từ **`33` xuống còn `2` ca** (`#6579 L1` và `#7414 L5`, đều là `E7` căn lệch tâm hai đầu cụm điểm).

3. **Biến động từ pre-label gốc `r0` (`900` hộp) tới `v1` (`532` hộp) và ca pre-label sót xuyên cả chuỗi:**
   Đo bằng `scripts/prelabel.py cost` trên đủ `30` frame (`r0 -> v1`), từ **`900` hộp pre-label** ban đầu (gồm `594` hộp `<= 30 m`, `306` hộp `30–50 m`, **`0 Truck`**, **`0 Bus`**), nhóm giữ `360` hộp, sửa `114`, xóa `426` hộp ma/dư và thêm mới `58` hộp để đạt **`532` hộp `v1`** (`335` hộp `<= 30 m`, `196` hộp `30–50 m`, `1` hộp `> 50 m`, mức tiết kiệm trung bình **`54,4%`**; riêng từng phần từ `48,0%` ở `L2` tới `64,8%` ở `L3`). Một số ca pre-label sai/thiếu vẫn tồn tại xuyên cả chuỗi đến `v1` (như cụm xe đạp/hàng rào `#6942` ở `s05f24`, hộp `#7267` bị xe foreground `~8 m` chồng tia ở `cam08` che khuất trên `s05f42`, và `SUV 26,36 m` bị che một phần giữa hai xe ở `s04f23` chưa có hộp từ `r0`), là các vị trí ưu tiên kiểm khi đối chiếu với bảng Gold của Coach.
