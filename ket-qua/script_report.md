# Báo cáo Sprint Script và Cổng QC - Nhom7c (Day 24)

- File script: ket-qua/checks.py (8 luật gồm 3 luật starter và 5 luật nhóm viết thêm)
- Người phụ trách: An (Script Lead), phối hợp Phong, VietAnh, DuyAnh
- Phạm vi đo: Đầy đủ cả 4 phần việc L1, L2, L3, L4 (24 frame, 8 snapshot trước sửa mỗi vòng: r*_L1..L4_T.csv và r*_L1..L4_K1.csv).

## 1. Danh sách 8 luật trong ket-qua/checks.py

| Mã luật | Mã lỗi bắt | Nguồn | Tiêu chí kỹ thuật |
| --- | --- | --- | --- |
| R_DAY | E2 | Starter | Khoảng hở đáy hộp so với ground_z lệch > 0,30 m |
| R_SIZE | E3 | Starter | Một chiều (l, w, h) nằm ngoài khoảng Bảng 4.3 +/- 15% |
| R_PTS | E6 | Starter | Số điểm LiDAR trong hộp < 5 điểm |
| R_OVERLAP | E6 | Nhóm viết | Hai hộp trong cùng frame chồng lấn có BEV-IoU > 0,30 (hộp trùng) |
| R_GROUND_GHOST | E6 | Nhóm viết | Hộp có >= 5 điểm nhưng điểm nổi trên mặt đường (z > ground + 0,25 m) ít hơn 3 điểm hoặc < 15% tổng điểm |
| R_YAW_PCA | E1 | Nhóm viết | Xe dài (Car, Truck, Bus có >= 25 điểm nổi quanh tâm hộp, tỷ số trị riêng PCA >= 3,5, chiều dài cụm điểm trong (1,25*w; 1,35*l]) có trục chính lệch > 30 độ so với yaw |
| R_CENTER_OFFSET | E7 | Nhóm viết | Một đầu hoặc cạnh hộp rỗng > 0,35 m trong khi >= 15 điểm vật thể (đã trừ hộp lân cận) tràn ra ngoài phía đối diện |
| R_OCCLUDED | E8 | Nhóm viết | Xe (Car, Truck, Bus có 5 đến 150 điểm nổi) có vùng trống > 30% chiều dài hoặc > 65% bề rộng nhưng occluded = 0 |

## 2. Kết quả đo Vòng 1 toàn nhóm (ket-qua/script_eval_r1.json)

Đo trên 8 snapshot r1_L1..L4_T.csv và r1_L1..L4_K1.csv (không đo trên r1_*_K2.csv).

- audit_so_duoc: 134, audit_ngoai_mau: 0 (100% dòng audit khớp frame và box_id)
- co (cờ duy nhất): 167, khop: 113
- Recall tổng: 113/134 = 0,843 (84,3%)
- Precision tối thiểu tổng: 113/167 = 0,677 (67,7%). Đây là cận dưới vì nhiều cờ trên snapshot _T là lỗi thật bị K1 bỏ lọt rồi K2 mới bắt ở lượt 3 (nên xuất hiện thêm 1 cờ khop_audit=0 ở lượt 2).

### 2.1 Theo mã lỗi (Vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Giải thích null (nếu có) |
| --- | ---: | ---: | ---: | --- | --- | --- |
| E1 | 6 | 6 | 6 | 6/6 = 1,000 | 6/6 = 1,000 | Không có |
| E2 | 32 | 45 | 32 | 32/32 = 1,000 | 32/45 = 0,711 | 13 cờ thừa chủ yếu do K1 bỏ lọt rồi K2 mới sửa |
| E3 | 15 | 4 | 4 | 4/15 = 0,267 | 4/4 = 1,000 | 11 ca lệch nhẹ trong biên +/- 15% nên R_SIZE mặc định không gắn cờ |
| E4 | 1 | 0 | 0 | 0/1 = 0,000 | null (0/0) | Không có luật E4 vì phân biệt Bus/Truck cần ảnh camera |
| E6 | 11 | 6 | 6 | 6/11 = 0,545 | 6/6 = 1,000 | 5 ca còn lại là hộp ego (< 2,5 m) không thuộc ngưỡng < 5 điểm |
| E7 | 10 | 11 | 7 | 7/10 = 0,700 | 7/11 = 0,636 | 3 ca lệch dưới 0,35 m chưa qua ngưỡng R_CENTER_OFFSET |
| E8 | 59 | 95 | 58 | 58/59 = 0,983 | 58/95 = 0,611 | Phần lớn cờ khop_audit=0 là lỗi K1 bỏ lọt hoặc sót sang Vòng 2 |

### 2.2 Theo từng luật (Vòng 1)

| Luật | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Nhận xét |
| --- | ---: | ---: | --- | --- |
| R_DAY | 45 | 32 | 32/45 = 0,711 | Bắt trọn 100% ca E2 (32/32); 13 cờ lặp trên _T do K1 bỏ lọt |
| R_SIZE | 4 | 4 | 4/4 = 1,000 | Precision tuyệt đối cho các ca lệch kích thước > 15% |
| R_PTS | 5 | 5 | 5/5 = 1,000 | Bắt chính xác 100% hộp ma < 5 điểm |
| R_GROUND_GHOST | 1 | 1 | 1/1 = 1,000 | Bắt chính xác hộp chỉ có điểm mặt đất mà R_PTS bỏ qua |
| R_YAW_PCA | 6 | 6 | 6/6 = 1,000 | Bắt 100% ca lệch trục > 30 độ (6/6), không báo nhầm |
| R_CENTER_OFFSET | 11 | 7 | 7/11 = 0,636 | Bắt tốt 7/10 ca lệch tâm lớn, 4 cờ lặp hoặc tràn điểm ở lề |
| R_OCCLUDED | 95 | 58 | 58/95 = 0,611 | Đóng góp lớn nhất vào recall (58/59 ca E8) |
| R_OVERLAP | 0 | 0 | null (0/0) | Không có hộp trùng > 0,30 IoU trong r1_T/K1 vì NMS đã lọc; xem minh họa ở mục 3.3 |

## 3. Ví dụ minh họa (đã kiểm chứng bằng scripts/bev_viz.py)

### 3.1 Cờ bắt đúng (3 ca thật trên dữ liệu nhóm)
1. s04f37, box_id=15096 (L1, R_DAY bắt E2 và R_SIZE bắt E3): Hộp Cyclist lơ lửng +0,40 m (z_bot = -1,57 m, ground_z = -1,97 m), dài chỉ 0,75 m với 62 điểm tràn ngoài. Đã sửa ở K1 Vòng 1.
2. s03f47, box_id=6311 (L2, R_YAW_PCA bắt E1): Hộp xe lệch > 30 độ so với trục chính cụm điểm LiDAR, được R_YAW_PCA phát hiện chính xác ở r1_L2_T.csv và xoay lại khớp thân xe.
3. s02f47, box_id=5776 (L3, R_CENTER_OFFSET bắt E7): Hộp bị lệch tâm rõ (một đầu trống > 0,35 m và điểm tràn phía đối diện), được bắt đúng trên r1_L3_K1.csv và dịch tâm về đúng cụm điểm.

### 3.2 Cờ không khớp audit (khop_audit = 0, đã mở bev_viz.py kiểm chứng - 2 ca)
1. s01f47, box_id=14967 (L1, R_OCCLUDED): Không có trong audit_log_r1.csv, nhưng kiểm tra BEV (ket-qua/bev/r1_L1_T/s01f47_14967.png) cho thấy vùng trống 1,26/3,97 m (31,7%). Đây là lỗi thật bị sót ở Vòng 1 và đã được sửa ở Vòng 2.
2. s02f08, box_id=5757 (L3, R_PTS ở Vòng 2): Bị gắn cờ E6 (< 5 điểm LiDAR), nhưng là xe xa bị che khuất có thật trong phạm vi 50 m nên nhóm giữ lại hộp và ghi rõ lý do trong nhật ký cổng QC.

### 3.3 Ca tự tạo minh họa cho R_OVERLAP (ghi tách biệt ngoài số đo)
- Vì dữ liệu r1_T/K1 không có ca chồng lấn > 0,30 IoU, nhóm kiểm chứng riêng bằng bộ điểm tổng hợp local/test_checks_custom.py: R_OVERLAP bắt chính xác 2 hộp Car trùng nhau (tâm lệch 0,3 m, BEV-IoU > 0,85) và không báo nhầm trên 3 xe hợp lệ.

## 4. Cổng QC và kết quả đo lại Vòng 2 toàn nhóm (ket-qua/script_eval_r2.json)

- Vận hành cổng QC Vòng 2 trên cả 4 phần việc:
  - Tổng cờ phát sinh trên 8 snapshot Vòng 2 (r2_*_T và r2_*_K1): 14 cờ, trong đó 6 cờ khớp trực tiếp audit Vòng 2 (co_bi_script_co = co: R_OCCLUDED 2 ca, R_YAW_PCA 2 ca, R_CENTER_OFFSET 2 ca).
  - Các cờ còn lại gồm 5 cờ R_PTS trên xe xa bị che khuất thật (s02f08 #5757, s02f47 #5778, s03f34 #3423) được giữ lại có lý do sau khi xác minh, và 3 cờ lặp E7 ở mép cụm điểm.
  - Trên bộ snapshot khóa v1 (r2_L1..L4_K2.csv, tổng 426 hộp): chỉ còn 6 cờ ngoại lệ có lý do giữ lại (L1 = 0, L2 = 1, L3 = 2, L4 = 3), 0 cờ E2/E3/E8.
- So sánh Vòng 1 và Vòng 2 toàn nhóm:
  - Tổng lỗi audit toàn nhóm giảm từ 134 lỗi (Vòng 1) xuống 18 lỗi (Vòng 2), giảm 86,6%.
  - Recall tổng: Vòng 1 đạt 113/134 = 0,843; Vòng 2 đạt 6/18 = 0,333 (riêng E1, E7, E8 đều giữ recall 1,000; 12 ca không bị cờ là 9 ca E3 lệch nhẹ < 15% và 3 ca E2 tinh chỉnh 0,12-0,30 m nằm trong ngưỡng dung sai mặc định).
  - Precision tối thiểu: Vòng 1 đạt 113/167 = 0,677; Vòng 2 đạt 6/14 = 0,429 (giảm do mẫu số lỗi thật còn rất ít sau khi Vòng 1 đã lọc sạch lỗi lớn).
