# Báo cáo Sprint Script & Cổng QC · Nhom7c (Day 24)

- **File script:** `ket-qua/checks.py` (7 luật: 3 luật starter + 4 luật nhóm viết)
- **Người phụ trách:** An (Script Lead), phối hợp Phong, VietAnh, DuyAnh

## 1. Danh sách 7 luật trong `ket-qua/checks.py`

| Mã luật | Mã lỗi bắt | Nguồn | Tiêu chí kỹ thuật |
| --- | --- | --- | --- |
| `R_DAY` | `E2` | Starter | Khoảng hở đáy hộp so với `ground_z` lệch > 0,30 m |
| `R_SIZE` | `E3` | Starter | Một chiều `(l, w, h)` nằm ngoài khoảng Bảng 4.3 ± dung sai (`15%`, cập nhật theo Đơn đổi yêu cầu ở Vòng 2 nếu có) |
| `R_PTS` | `E6` | Starter | Số điểm LiDAR trong hộp < 5 điểm |
| `R_OVERLAP` | `E6` | **Nhóm viết** | Hai hộp trong cùng frame chồng lấn có BEV-IoU > 0,30 (hộp trùng) |
| `R_GROUND_GHOST` | `E6` | **Nhóm viết** | Hộp có ≥ 5 điểm nhưng điểm nổi trên mặt đường (`z > ground + 0,25 m`) ít hơn 3 điểm hoặc < 15% tổng điểm |
| `R_YAW_PCA` | `E1` | **Nhóm viết** | Xe dài (`Car`/`Truck`/`Bus`, ≥ 25 điểm nổi quanh tâm hộp, tỷ số trị riêng PCA ≥ 3,5, chiều dài cụm điểm trong `(1,25×w; 1,35×l]`) có trục chính lệch > 30° so với `yaw` |
| `R_CENTER_OFFSET` | `E7` | **Nhóm viết** | Một đầu/cạnh hộp rỗng > 0,35 m trong khi ≥ 15 điểm vật thể (không thuộc hộp lân cận) tràn ra ngoài phía đối diện |

## 2. Kết quả đo Vòng 1 (`ket-qua/script_eval_r1.json`)

*(Đo trên tất cả snapshot `_T` và `_K1` của L1–L4, không đo trên `_K2`.)*

- **Tổng quan:**
  - `audit_so_duoc`: `[X]` · `audit_ngoai_mau`: `[...]` (ví dụ `E5` chưa có hộp)
  - `co` (cờ duy nhất): `[Y]` · `khop`: `[K]`
  - **Recall tổng:** `[K/X = ...]` *(nếu mẫu số = 0 ghi `null` và giải thích)*
  - **Precision tối thiểu tổng:** `[K/Y = ...]` *(cận dưới vì người kiểm cũng có thể bỏ sót)*

### 2.1 Theo mã lỗi (Vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | | | | | |
| E2 | | | | | |
| E3 | | | | | |
| E6 | | | | | |
| E7 | | | | | |

### 2.2 Theo từng luật (Vòng 1)

| Luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Nhận xét |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | | | | |
| `R_SIZE` | | | | |
| `R_PTS` | | | | |
| `R_OVERLAP` | | | | |
| `R_GROUND_GHOST` | | | | |
| `R_YAW_PCA` | | | | |
| `R_CENTER_OFFSET` | | | | |

## 3. Ví dụ minh họa (đã kiểm chứng bằng `bev_viz.py` / CVAT)

### 3.1 Cờ bắt đúng (tối đa 3 ca thật; nếu thiếu ca thật ghi riêng ca tự tạo bên dưới)
1. **`[frame / box_id / luật / mã lỗi]`:** `[Mô tả số đo và bằng chứng]`
2. **`[frame / box_id / luật / mã lỗi]`:** `[Mô tả số đo và bằng chứng]`
3. **`[frame / box_id / luật / mã lỗi]`:** `[Mô tả số đo và bằng chứng]`

### 3.2 Cờ nhầm (`khop_audit=0`, đã mở `bev_viz.py` xác nhận — tối đa 2 ca)
1. **`[frame / box_id / luật]`:** `[Vì sao cờ nhầm? Ví dụ: vật thật bị che khuất nên ít điểm, hoặc là lỗi thật mà người kiểm vòng 1 bỏ sót]`
2. **`[frame / box_id / luật]`:** `[Nguyên nhân và hướng chỉnh ngưỡng]`

### 3.3 Ca tự tạo (chỉ điền nếu dữ liệu thật thiếu ví dụ cho luật mới — ghi tách biệt ngoài số đo)
- Đã kiểm thử tự động trên bộ điểm tổng hợp (`local/test_checks_custom.py`): cả 4 luật mới (`R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_PCA`, `R_CENTER_OFFSET`) đều bắt đúng 100% ca lỗi tổng hợp và không báo nhầm trên 3 xe hợp lệ.

## 4. Cổng QC và kết quả đo lại Vòng 2 (`ket-qua/script_eval_r2.json`)

- **Thay đổi luật cho Vòng 2 (nếu có từ Đơn đổi yêu cầu):** `[Ví dụ: siết SIZE_TOL hoặc giữ nguyên]`
- **Tổng số cờ cổng QC Vòng 2 trước khi chuyền:** `[tổng cờ]` · Đã sửa: `[số ca]` · Giữ lại có lý do: `[số ca + lý do chính]`
- **So sánh Vòng 1 → Vòng 2:**
  - Recall: `[V1]` → `[V2]` (kèm tử/mẫu)
  - Precision tối thiểu: `[V1]` → `[V2]` (kèm tử/mẫu)
  - Nhận xét luật bắt tốt nhất & điểm còn hạn chế: `[Điền sau khi chạy script_eval_r2.json]`
