# Guideline Gán Nhãn Cuboid 3D - v1

- Nhóm: Nhom7c | Lớp: K5-L2 | Phiên bản: v1 | Phụ trách: Phong (Guideline Owner)
- Phạm vi áp dụng: Vòng 2 (T6) và Nghiệm thu QC 5 (T7). Chỉ áp dụng các đề xuất có trạng thái da_duyet trong ket-qua/cr_form.csv (DX-01, DX-02, DX-03). Đề xuất DX-04 (cho_duyet) chưa áp dụng chính thức, các ca mơ hồ đánh dấu chờ phân xử.

## 1. Phạm vi và Bảng 4.3 VF (5 lớp cố định)

- Phạm vi: Gán trong bán kính ngang <= 50 m theo tâm hộp (x, y). Hệ trục: x sang trái, y ra sau, z hướng lên; yaw từ +x ngược chiều kim đồng hồ (rad).
- Chế độ CVAT: Chỉ dùng cuboid Shape thẳng đứng (rx = ry = 0) cho từng frame, không dùng Track hay nội suy.

| Lớp | Dài l (m) | Rộng w (m) | Cao h (m) |
| --- | ---: | ---: | ---: |
| Car | 3.80 - 5.30 | 1.70 - 2.10 | 1.40 - 2.10 |
| Truck | 2.00 - 16.00 | 1.50 - 2.60 | 0.80 - 4.10 |
| Bus | 10.00 - 18.50 | 2.50 - 3.10 | 3.00 - 3.50 |
| Cyclist | 1.60 - 3.50 | 0.50 - 1.50 | 1.40 - 2.00 |
| Pedestrian | 0.30 - 0.90 | 0.30 - 0.90 | 0.90 - 1.95 |

## 2. Năm quy tắc đo được (cập nhật v1)

- [R-N7C-01] Che khuất (cập nhật theo DX-01): Bật occluded=1 khi >= 15-20% thân vật bị che trên camera/LiDAR, hoặc khi xe Car/Truck/Bus (5-150 điểm nổi) có vùng trống > 30% chiều dài hoặc > 65% bề rộng trên LiDAR. Bắt buộc chạy R_OCCLUDED trong ket-qua/checks.py trước khi chuyển lượt. Sai ghi E8 (nhe).
- [R-N7C-02] Thưa điểm và phạm vi (giữ nguyên v0, DX-04 đang cho_duyet): Trong <= 50 m, gán mọi vật có >= 5 điểm LiDAR trong hộp, hoặc < 5 điểm nhưng xác nhận rõ vật thật trên ảnh camera. Hộp < 5 điểm không có vật thật là hộp ma E6 (chinh). Vật đủ điều kiện mà thiếu hộp ghi E5 (nang nếu <= 30 m; chinh nếu 30-50 m).
- [R-N7C-03] Hướng đầu xe (giữ nguyên v0): Đối chiếu ảnh camera để phân biệt đầu và đuôi (đèn pha = đầu, đèn hậu = đuôi; xe đỗ vẫn quay mũi tên theo đầu xe). Sai lệch yaw <= 30 độ là đạt; lệch 30-90 độ ghi E1 (chinh); lệch > 90 độ ghi E1 (nang). Kết hợp R_YAW_PCA để bắt lệch trục > 30 độ.
- [R-N7C-04] Đáy chạm đường, kích thước và tâm (cập nhật theo DX-02 và DX-03):
  - Đáy z (DX-02): Hạ nguyên hộp ở view Side (không kéo riêng cạnh đáy) kết hợp chạy R_DAY, đạt |z_day - ground_z| <= 0,30 m (ưu tiên tinh chỉnh <= 0,12 m ở xe <= 30 m). Vượt ngưỡng ghi E2 (chinh).
  - Kích thước (DX-03): Kích thước l, w, h phải nằm trong khoảng chuẩn Bảng 4.3 (không để ngắn hơn ngưỡng tối thiểu như Car l < 3,80 m hoặc w < 1,70 m) và đạt 0 cờ R_SIZE. Vượt ghi E3 (chinh).
  - Tâm hộp: Lệch > 0,30 m so với cụm điểm (hoặc BEV-IoU trong [0,5; 0,7) khi chấm Gold) ghi E7 (chinh). Kết hợp R_CENTER_OFFSET trước khi chuyển lượt.
- [R-N7C-05] Ranh giới lớp (giữ nguyên v0): Sedan/SUV/hatchback/MPV chở khách gán Car; xe bán tải, van chở hàng, xe tải gán Truck; xe khách dài >= 10,0 m (rộng 2,5-3,1 m) gán Bus. Người lái xe đạp/xe máy gộp 1 hộp Cyclist; người đi bộ hoặc dắt xe tách Pedestrian (nhầm Pedestrian và Cyclist ghi E4 nang; nhầm lớp xe ghi E4 chinh).

## 3. Cổng QC bắt buộc ở Vòng 2

- Trước khi chuyển phần việc từ T sang K1 và từ K1 sang K2, bắt buộc chạy `python ket-qua/checks.py <snapshot> --data-vf "data\Data-VF"`.
- Mọi cờ phát sinh phải sửa dứt điểm hoặc ghi rõ lý do giữ lại (ví dụ xe xa bị che khuất có < 5 điểm nhưng xác nhận rõ trên camera).
- Nhật ký vòng 2 (ket-qua/audit_log_r2.csv) bổ sung cột co_bi_script_co (co/khong).

## 4. Changelog v0 len v1

| Mã đề xuất | Rule ID | Trạng thái | Thay đổi áp dụng trong v1 |
| --- | --- | --- | --- |
| DX-01 | R-N7C-01 | da_duyet | Bổ sung tiêu chí đo vùng trống LiDAR (>30% dài hoặc >65% rộng) và chạy cổng QC R_OCCLUDED cho E8 |
| DX-02 | R-N7C-04 | da_duyet | Bắt buộc kiểm đáy z bằng view Side kết hợp R_DAY trước khi chuyền; ưu tiên sai số <= 0,12 m ở <= 30 m |
| DX-03 | R-N7C-04 | da_duyet | Siết kích thước l, w, h về đúng khoảng chuẩn Bảng 4.3, xử lý các hộp Car nhỏ hơn ngưỡng tối thiểu ở xe xa |
| DX-04 | R-N7C-02 | cho_duyet | Chưa áp dụng vào v1; giữ nguyên quy tắc v0 và đánh dấu ca mơ hồ chờ phân xử nếu gặp trong QC 5 |
