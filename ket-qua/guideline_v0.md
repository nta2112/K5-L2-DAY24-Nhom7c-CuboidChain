# Guideline Gán Nhãn Cuboid 3D · v0

**Nhóm:** Nhom7c | **Lớp:** K5-L2 | **Phiên bản:** v0 | **Phụ trách:** Phong (Guideline owner)

## 1. Phạm vi & Bảng 4.3 VF (5 lớp cố định)
- **Phạm vi:** Gán trong bán kính ngang ≤ 50 m theo tâm hộp `(x, y)`. Hệ trục: `x` sang trái, `y` ra sau, `z` hướng lên; `yaw` từ `+x` ngược chiều kim đồng hồ (rad).
- **Chế độ CVAT:** Chỉ dùng cuboid **Shape** thẳng đứng (`rx = ry = 0`) cho từng frame; không dùng Track hay nội suy.

| Lớp | Dài `l` (m) | Rộng `w` (m) | Cao `h` (m) |
| --- | ---: | ---: | ---: |
| `Car` | 3.8 – 5.3 | 1.7 – 2.1 | 1.4 – 2.1 |
| `Truck` | 2.0 – 16.0 | 1.5 – 2.6 | 0.8 – 4.1 |
| `Bus` | 10.0 – 18.5 | 2.5 – 3.1 | 3.0 – 3.5 |
| `Cyclist` | 1.6 – 3.5 | 0.5 – 1.5 | 1.4 – 2.0 |
| `Pedestrian` | 0.3 – 0.9 | 0.3 – 0.9 | 0.9 – 1.95 |

## 2. Năm quy tắc đo được (`[R-N7C-01]` – `[R-N7C-05]`)
- **`[R-N7C-01]` Che khuất (`occluded`):** Bật `occluded=1` khi ≥ 15–20% thân vật bị che trên camera/LiDAR (theo quy tắc Day 13); dưới ngưỡng đặt `occluded=0`. Sai ghi `E8` (`nhe`).
- **`[R-N7C-02]` Thưa điểm & phạm vi:** Trong ≤ 50 m, gán mọi vật có ≥ 5 điểm LiDAR trong hộp, hoặc < 5 điểm nhưng xác nhận rõ vật thật trên ảnh camera. Hộp < 5 điểm không có vật thật là hộp ma (`E6`, `chinh`). Vật đủ điều kiện mà thiếu hộp ghi `E5` (`nang` nếu ≤ 30 m; `chinh` nếu 30–50 m).
- **`[R-N7C-03]` Hướng đầu xe (`yaw`):** Đối chiếu ảnh camera để phân biệt đầu/đuôi (đèn pha = đầu, đèn hậu = đuôi; xe đỗ vẫn quay mũi tên theo đầu xe). Sai lệch `yaw` ≤ 30° là đạt; lệch 30°–90° ghi `E1` (`chinh`); lệch > 90° (ngược đầu) ghi `E1` (`nang`).
- **`[R-N7C-04]` Đáy chạm đường (`z`), kích thước & tâm:** Hạ nguyên hộp ở view Side (không kéo riêng cạnh đáy) sao cho `|z_đáy − z_mặt_đường| ≤ 0,30 m` (vượt ghi `E2`, `chinh`). Kích thước `l, w, h` lệch ≤ 15% so với vật và nằm trong Bảng 4.3 ± 15% (vượt ghi `E3`, `chinh`). Tâm hộp lệch rõ > 0,30 m so với cụm điểm (hoặc BEV-IoU ∈ [0,5; 0,7) khi chấm Gold) ghi `E7` (`chinh`).
- **`[R-N7C-05]` Ranh giới lớp:** Sedan/SUV/hatchback/MPV chở khách → `Car`; xe bán tải (pickup có thùng mở), van chở hàng, xe tải → `Truck`; xe khách dài ≥ 10,0 m (rộng 2,5–3,1 m) → `Bus`. Người ngồi/lái xe đạp hoặc xe máy gộp 1 hộp `Cyclist`; người đi bộ hoặc dắt xe tách `Pedestrian` (nhầm `Pedestrian ↔ Cyclist` ghi `E4`, `nang`; nhầm lớp xe ghi `E4`, `chinh`).

## 3. Bảng mã lỗi chuẩn (`E1–E8`) & Quy ước ghi nhận

| Mã | Lỗi | Tiêu chí nhận ra đo được | Mức mặc định |
| --- | --- | --- | --- |
| `E1` | Sai hướng | Yaw lệch > 90° so với đầu xe (`nang`, ngược đầu); lệch 30°–90° (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hộp hở hoặc chìm `> 0,30 m` so với mặt đường (`\|z_đáy − z_đất\| > 0,30 m`) | `chinh` |
| `E3` | Sai kích thước | `l`, `w` hoặc `h` lệch `> 15%` so với vật hoặc ngoài Bảng 4.3 ± 15% | `chinh` |
| `E4` | Sai lớp | Nhầm `Pedestrian ↔ Cyclist` (`nang`); nhầm `Car/Truck/Bus` (`chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện `[R-N7C-02]` trong 50 m không có hộp (`≤ 30 m`: `nang`; `30–50 m`: `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (< 5 điểm, nhiễu nền đất, tường, cây) | `chinh` |
| `E7` | Lệch tâm | Tâm lệch `> 0,30 m` so với cụm điểm (Gold: cặp ghép BEV-IoU ∈ `[0,5; 0,7)`) | `chinh` |
| `E8` | Sai `occluded` | Cờ `occluded` bật/tắt sai ngưỡng 15–20% che khuất | `nhe` |

- **Ghi nhật ký:** Mọi dòng trong `audit_log_r1.csv` / `r2.csv` phải ghi rõ `nguon_loi` (`T` = tác giả, `K1` = K1 làm hỏng, `PL` = tồn từ pre-label) và bằng chứng đo được (kèm Rule ID) ở cột `ghi_chu`.
- **Đổi quy tắc:** Mọi sửa đổi phải qua `cr_form.csv`; vòng 2 chỉ áp dụng đề xuất `da_duyet` trong `guideline_v1.md` (ca mơ hồ đang `cho_duyet` đánh dấu chờ phân xử, không tự ý sửa).
