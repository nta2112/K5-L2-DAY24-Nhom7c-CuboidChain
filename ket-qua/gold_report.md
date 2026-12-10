# Báo Cáo Đối Chiếu Gold - Nhom7c (Day 24)

- Phụ trách tổng hợp: DuyAnh (QA Lead), phối hợp An, Phong, VietAnh
- Bộ snapshot v1 đã khóa nộp để Coach so Gold: ket-qua/snapshots/r2_L1_K2.csv (79 hộp), r2_L2_K2.csv (91 hộp), r2_L3_K2.csv (93 hộp), r2_L4_K2.csv (163 hộp) - tổng 426 cuboid trên 24 frame.
- Mã băm SHA256 bộ snapshot v1: 0d676a2371968d37105fcc0fff0f6d894cd4c1324615eab045669afb0ec5852c

## 1. Bảng kết quả Gold do Coach công bố (điền trực tiếp từ bảng chiếu của Coach)

Lưu ý theo SUBMISSION.md: Gold ẩn không nằm trong máy học viên và không commit lên fork. Bảng dưới giữ sẵn đúng các chỉ số để điền số chính thức ngay khi Coach chiếu kết quả chấm trên bộ r2_L1..L4_K2.csv:

| Chỉ số chấm Gold (23 điểm) | Giá trị Coach công bố | Ngưỡng điểm Rubric |
| --- | --- | --- |
| F1 có trọng số theo lớp (BEV-IoU >= 0,50) | (chờ Coach công bố) | 0 điểm ở <= 0,50; tối đa 15 điểm ở >= 0,85 |
| F1 lớp Car / Truck / Bus / Cyclist / Pedestrian | (chờ Coach công bố) | Chi tiết theo lớp |
| Số ca ngược đầu (lệch yaw > 90 độ) | (chờ Coach công bố) | 0 ca = 4đ; 1 ca = 3đ; 2 ca = 1đ; >= 3 ca = 0đ |
| Sai số đáy trung bình (m) | (chờ Coach công bố) | <= 0,20 m (cùng sai số kích thước <= 15% = 4đ) |
| Sai số kích thước trung bình (%) | (chờ Coach công bố) | <= 15% |
| Chuyển tiếp T -> K1 -> K2 (bắt thật / gây thêm / bỏ lọt) | (chờ Coach công bố) | Đối chiếu từ r2_*_T, r2_*_K1, r2_*_K2 |

## 2. Số liệu tự đối chiếu dây chuyền trước mở Gold (r0 -> r1 -> r2_K2)

| Phần việc | Hộp r0 (pre-label) | Hộp cuối v1 (r2_K2) | Giữ nguyên (kept) | Đã sửa (edited) | Đã xóa (deleted) | Thêm mới (added) | Chi phí sửa | Tiết kiệm công |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 (An) | 174 | 79 | 52 | 25 | 97 | 2 | 43,6 | 44,8% |
| L2 (Phong) | 181 | 91 | 47 | 35 | 99 | 9 | 56,2 | 38,2% |
| L3 (VietAnh) | 187 | 93 | 51 | 36 | 100 | 6 | 54,0 | 41,9% |
| L4 (DuyAnh) | 191 | 163 | 85 | 70 | 36 | 8 | 53,8 | 67,0% |
| Tổng nhóm | 733 | 426 | 235 | 166 | 332 | 25 | 207,6 | 51,3% |

## 3. Ba nhận xét có số liệu về rủi ro chất lượng và bài học từ dây chuyền

1. **Lỗi có khả năng còn sót sau v1:** Dù tổng lỗi audit giảm 86,6% (từ 134 lỗi ở Vòng 1 xuống 18 lỗi ở Vòng 2) và mẫu QC 5 đạt 0/64 lỗi chính, trên bộ v1 (426 hộp) vẫn còn 6 cờ ngoại lệ từ checks.py (L2 = 1, L3 = 2, L4 = 3; chủ yếu là 3 ca R_PTS < 5 điểm ở xe xa bị che khuất và 3 ca E7 ở mép cụm điểm). Ngoài ra, với 64 mẫu QC, khoảng tin cậy Wilson 95% của tỷ lệ lỗi chính là 0,0%-5,7%, nghĩa là vẫn có xác suất nhỏ tồn tại vài hộp lệch hình học ở dải 30-50 m chưa lọt vào mẫu.
2. **Thao tác kiểm có thể gây thêm lỗi và cách phòng tránh:** Qua 2 vòng kiểm (134 + 18 = 152 dòng audit), nhóm không ghi nhận ca sửa hỏng (nguon_loi = K1 bằng 0), nhưng rủi ro lớn nhất khi thao tác trên CVAT 3D là kéo nhầm chấm góc thay vì kéo lòng hộp ở view Side (làm thay đổi chiều cao h thay vì hạ z đáy) hoặc xoay nhầm hướng đầu/đuôi 180 độ khi không đối chiếu ảnh camera. Cách phòng tránh bắt buộc là chạy checks.py (R_DAY, R_SIZE, R_YAW_PCA) trước khi lưu và đối chiếu đèn pha/đèn hậu trên ảnh camera cho mọi xe đứng yên.
3. **Điểm pre-label sai mà cả nhóm dễ cùng giữ nguyên (đồng thuận không đồng nghĩa với đúng):** Trong 426 hộp cuối v1, có tới 235 hộp (55,2%) được giữ nguyên từ pre-label PointPillars (r0). Ở phần L4 (163 hộp giữ lại từ 191 pre-label, chỉ xóa 36 hộp so với 97-100 hộp bị xóa ở L1-L3), tỷ lệ giữ nguyên cao bất thường là dấu hiệu cho thấy một số hộp ma ở lùm cây hoặc hướng ngược đầu 180 độ từ pre-label (score_thr = 0,1) có thể đã đi qua cả 3 lượt mà không xuất hiện dòng nào trong audit log. Cần đối chiếu trực tiếp với Gold của Coach để xác định chính xác tỷ lệ false positive và ca ngược đầu còn ẩn ở các hộp giữ nguyên này.
