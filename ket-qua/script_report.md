# Báo cáo Sprint Script và Cổng QC - Nhom7c (Day 24)

- File script: ket-qua/checks.py (8 luật gồm 3 luật starter và 5 luật nhóm viết thêm)
- Người phụ trách: An (Script Lead), phối hợp Phong, VietAnh, DuyAnh
- Phạm vi số liệu hiện tại: Đã đo đầy đủ trên phần việc L1 (6 frame, 79 cuboid, Vòng 1 và Vòng 2). Khi nhóm gộp đủ L2, L3, L4 vào ket-qua/snapshots/ và audit_log_r1/r2.csv, chạy lại scripts/script_eval.py kèm --schedule để cập nhật số tổng cả 4 phần việc.

## 1. Danh sách 8 luật trong ket-qua/checks.py

| Mã luật | Mã lỗi bắt | Nguồn | Tiêu chí kỹ thuật |
| --- | --- | --- | --- |
| R_DAY | E2 | Starter | Khoảng hở đáy hộp so với ground_z lệch > 0,30 m |
| R_SIZE | E3 | Starter | Một chiều (l, w, h) nằm ngoài khoảng Bảng 4.3 ± 15% |
| R_PTS | E6 | Starter | Số điểm LiDAR trong hộp < 5 điểm |
| R_OVERLAP | E6 | Nhóm viết | Hai hộp trong cùng frame chồng lấn có BEV-IoU > 0,30 (hộp trùng) |
| R_GROUND_GHOST | E6 | Nhóm viết | Hộp có >= 5 điểm nhưng điểm nổi trên mặt đường (z > ground + 0,25 m) ít hơn 3 điểm hoặc < 15% tổng điểm |
| R_YAW_PCA | E1 | Nhóm viết | Xe dài (Car, Truck, Bus có >= 25 điểm nổi quanh tâm hộp, tỷ số trị riêng PCA >= 3,5, chiều dài cụm điểm trong (1,25*w; 1,35*l]) có trục chính lệch > 30 độ so với yaw |
| R_CENTER_OFFSET | E7 | Nhóm viết | Một đầu hoặc cạnh hộp rỗng > 0,35 m trong khi >= 15 điểm vật thể (đã trừ hộp lân cận) tràn ra ngoài phía đối diện |
| R_OCCLUDED | E8 | Nhóm viết | Xe (Car, Truck, Bus có 5 đến 150 điểm nổi) có vùng trống > 30% chiều dài hoặc > 65% bề rộng nhưng occluded = 0 |

## 2. Kết quả đo Vòng 1 (ket-qua/script_eval_r1.json, phần L1)

Đo trên 2 snapshot trước sửa là r1_L1_T.csv và r1_L1_K1.csv (không đo trên r1_L1_K2.csv).

- audit_so_duoc: 14, audit_ngoai_mau: 0 (100% dòng audit khớp frame và box_id)
- co (cờ duy nhất): 18, khop: 10
- Recall tổng: 10/14 = 0,714 (71,4%)
- Precision tối thiểu tổng: 10/18 = 0,556 (55,6%). Đây là cận dưới vì có 4 cờ trên r1_L1_T.csv là lỗi thật bị K1 bỏ lọt rồi K2 mới bắt, và 2 cờ (#14967, #15049) là lỗi thật bị sót qua cả Vòng 1 rồi mới sửa ở Vòng 2.

### 2.1 Theo mã lỗi (Vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Giải thích null (nếu có) |
| --- | ---: | ---: | ---: | --- | --- | --- |
| E2 | 1 | 1 | 1 | 1/1 = 1,000 | 1/1 = 1,000 | Không có |
| E3 | 4 | 2 | 2 | 2/4 = 0,500 | 2/2 = 1,000 | Không có |
| E4 | 1 | 0 | 0 | 0/1 = 0,000 | null (0/0) | Không có luật gắn cờ E4 vì cần ảnh camera phân biệt lớp |
| E7 | 1 | 0 | 0 | 0/1 = 0,000 | null (0/0) | Ca #15043 lệch nhẹ 0,14 m, dưới ngưỡng 0,35 m của R_CENTER_OFFSET |
| E8 | 7 | 15 | 7 | 7/7 = 1,000 | 7/15 = 0,467 | 6/8 cờ khop_audit=0 thực chất là lỗi bị K1 hoặc K2 bỏ sót ở Vòng 1 |

### 2.2 Theo từng luật (Vòng 1)

| Luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Nhận xét |
| --- | ---: | ---: | --- | --- |
| R_DAY | 1 | 1 | 1/1 = 1,000 | Bắt chính xác ca lơ lửng +0,40 m |
| R_SIZE | 2 | 2 | 2/2 = 1,000 | Bắt đúng 2 ca sai kích thước lớn (>15%); 2 ca còn lại (3,47 m và 1,56 m) nằm trong dung sai ±15% |
| R_OCCLUDED | 15 | 7 | 7/15 = 0,467 | Đạt 100% recall cho E8 (7/7); sau khi soi bằng bev_viz.py, 2 ca #14967 và #15049 là lỗi thật bị sót ở Vòng 1 chứ không phải cờ nhầm |
| R_PTS, R_OVERLAP, R_GROUND_GHOST, R_YAW_PCA, R_CENTER_OFFSET | 0 | 0 | null (0/0) | Không có cờ trên r1_L1_T/K1.csv do các hộp ma và lệch trục đã được sửa hết ở Lượt 1 (từ 77 cờ trên r0_L1.csv xuống còn 3 cờ trước khi thêm R_OCCLUDED) |

## 3. Ví dụ minh họa (đã kiểm chứng bằng scripts/bev_viz.py tại ket-qua/bev/r1_L1_T/)

### 3.1 Cờ bắt đúng (3 ca thật trên L1)
1. s04f37, box_id=15096 (R_DAY bắt E2 và R_SIZE bắt E3): Hộp Cyclist có z_bot = -1,57 m trong khi ground_z = -1,97 m (lơ lửng +0,40 m), chiều dài chỉ 0,75 m (nhỏ hơn ngưỡng 1,6 m) với 62 điểm tràn ngoài. Đã hạ đáy và nới l = 1,85 m ở lượt K1.
2. s04f37, box_id=15095 (R_SIZE bắt E3): Hộp gắn nhãn Bus nhưng dài 6,40 m, cao 2,39 m (dưới ngưỡng Bus tối thiểu 10,0 m x 3,0 m). Đã đổi lớp sang Truck và chỉnh w = 2,55 m, h = 2,73 m ở lượt K1.
3. s02f06, box_id=14998 (R_OCCLUDED bắt E8): Hộp Car chỉ còn 27 điểm nổi với vùng trống dọc thân 3,21/3,61 m (88,9% bị che khuất) nhưng occluded = 0. Đã bật occluded = 1 ở lượt K1.

### 3.2 Cờ không khớp audit (khop_audit = 0, đã mở bev_viz.py kiểm chứng - 2 ca)
1. s01f47, box_id=14967 (R_OCCLUDED bắt E8): Không có trong audit_log_r1.csv, nhưng ảnh BEV cho thấy vùng trống dọc thân 1,26/3,97 m (31,7%). Đây là lỗi thật người kiểm Vòng 1 bỏ sót, đã sửa ở Vòng 2 (r2_L1_K1.csv).
2. s04f05, box_id=15049 (R_OCCLUDED bắt E8): Không có trong audit_log_r1.csv, đo LiDAR cho thấy vùng trống bề ngang 1,33/1,81 m (73,0%, 51 điểm nổi do bị che mặt xa). Đây cũng là lỗi che khuất thật đã được cổng QC Vòng 2 bắt và xử lý.

### 3.3 Minh họa các luật còn lại ngoài số đo Vòng 1 (trên r0_L1.csv và bộ test tổng hợp)
- Trên snapshot pre-label gốc ket-qua/snapshots/r0_L1.csv (174 hộp): checks.py bắt được 77 cờ gồm R_DAY = 56, R_CENTER_OFFSET = 11, R_YAW_PCA = 4, R_PTS = 4, R_SIZE = 2.
- Trên bộ điểm tổng hợp độc lập (local/test_checks_custom.py): cả 4 luật hình học bổ sung (R_OVERLAP, R_GROUND_GHOST, R_YAW_PCA, R_CENTER_OFFSET) đều đạt recall 1,000 (7/7 luật bắt đúng) và 0 cờ nhầm trên 3 xe hợp lệ.

## 4. Cổng QC và kết quả đo lại Vòng 2 (ket-qua/script_eval_r2.json, phần L1)

- Cập nhật luật cho Vòng 2: Dùng đầy đủ 8 luật trong ket-qua/checks.py (có R_OCCLUDED) làm cổng QC trước khi chuyển lượt.
- Kết quả chạy cổng QC trên L1 Vòng 2:
  - Sau Lượt 1 (r2_L1_T.csv): checks.py báo 2 cờ (#14967 và #15049, đều thuộc R_OCCLUDED / E8).
  - Sau Lượt 2 (r2_L1_K1.csv): K1 xử lý xong 2/2 cờ (co_bi_script_co = co, 0 cờ giữ lại) và sửa thêm 1 ca kích thước xe xa (#15042).
  - Sau Lượt 3 (r2_L1_K2.csv, bản khóa v1 của L1): 0 cờ còn lại trên 79 hộp, toàn bộ đạt chuẩn Bảng 4.3, đáy và occluded.
- So sánh Vòng 1 và Vòng 2 (phần L1):
  - Tổng số lỗi tìm thấy qua K1 và K2 giảm từ 14 lỗi (Vòng 1) xuống 5 lỗi (Vòng 2), giảm 64,3%.
  - Lỗi của tác giả An (nguon_loi = T) giảm từ 5 lỗi/79 hộp (0,633 lỗi/10 hộp) xuống 2 lỗi/79 hộp (0,253 lỗi/10 hộp), giảm 60,0%, đạt 100% mục tiêu cá nhân (mục tiêu giảm >= 50%).
  - Precision tối thiểu của script tăng từ 0,556 (10/18) ở Vòng 1 lên 1,000 (2/2) ở Vòng 2.
  - Recall của script ở Vòng 1 là 0,714 (10/14), ở Vòng 2 là 0,400 (2/5). Riêng E8 giữ mức 1,000 (2/2), còn 3 ca E3 (#15042, #15051, #15002) chỉ lệch dưới 5% so với ngưỡng Bảng 4.3 nên nằm trong ngưỡng ±15% mặc định của R_SIZE (nếu siết SIZE_TOL xuống 0,05 theo Đơn A thì R_SIZE bắt đủ 3/3 ca này).
