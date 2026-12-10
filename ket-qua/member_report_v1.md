# Báo cáo điểm yếu v1 (kết quả sau Vòng 2) - Nhom7c

- Người soạn: VietAnh (Audit Lead)
- Nguồn: ket-qua/audit_log_r1.csv (134 dòng), ket-qua/audit_log_r2.csv (18 dòng; L1 = 5, L2 = 4, L3 = 3, L4 = 6), ket-qua/audit_report_r1.json, ket-qua/audit_report_r2.json.
- Ghi chú so sánh: Cả hai vòng đều đo trên cùng cơ sở (số lỗi nguồn T trên 10 hộp của snapshot r*_T) và cùng 24 frame. Vòng 2 áp dụng guideline v1 (DX-01, DX-02, DX-03) cùng cổng QC checks.py 8 luật; lịch chuyền đổi chỗ K1 và K2 theo schedule_r2.csv (tự kiểm online theo phê duyệt GV).

## Bảng 1 - Mã lỗi x tác giả Vòng 2 (nguon_loi = T)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng V2 | Số hộp r2_*_T | Lỗi / 10 hộp (V1 -> V2) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| An (L1) | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 79 | 0,63 -> 0,25 |
| Phong (L2) | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 3 | 91 | 0,44 -> 0,33 |
| VietAnh (L3) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 93 | 3,04 -> 0,22 |
| DuyAnh (L4) | 1 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 5 | 163 | 0,79 -> 0,31 |
| Tổng nhóm | 2 | 3 | 5 | 0 | 0 | 0 | 2 | 0 | 12 | 426 | 1,21 -> 0,28 |

## Bảng 2 - Lỗi bị bỏ lọt x người kiểm Vòng 2 (K1 bỏ, K2 mới bắt)

| Người kiểm K1 (theo schedule_r2) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt V2 | Gây thêm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| VietAnh (K1 của L1) | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| DuyAnh (K1 của L2) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| An (K1 của L3) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| Phong (K1 của L4) | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| Tổng nhóm | 0 | 3 | 5 | 0 | 0 | 0 | 0 | 0 | 8 | 0 |

## Bảng 3 - Đánh giá mức đạt mục tiêu cải thiện cá nhân (tính 7 điểm Rubric)

Công thức theo RUBRIC.md: Tỷ lệ đạt = (số V2 - số V1) / (mục tiêu - số V1), giới hạn trong [0; 1].

| Thành viên | Chỉ số theo dõi (cùng đơn vị) | Vòng 1 | Mục tiêu | Vòng 2 | Mức giảm thực tế | Tỷ lệ đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| An | Tổng lỗi nguồn T / 10 hộp (L1) | 0,63 | <= 0,32 | 0,25 | Giảm 60,3% | 1,00 (100%) |
| Phong | Lỗi E3 nguồn T / 10 hộp (L2) | 0,33 | <= 0,16 | 0,11 | Giảm 66,7% | 1,00 (100%) |
| VietAnh | Tổng lỗi nguồn T / 10 hộp (L3) | 3,04 | <= 0,76 | 0,22 | Giảm 92,8% | 1,00 (100%) |
| DuyAnh | Tổng lỗi nguồn T / 10 hộp (L4) | 0,79 | <= 0,39 | 0,31 | Giảm 60,8% | 1,00 (100%) |

- Trung bình tỷ lệ đạt mục tiêu của cả 4 thành viên: (1,00 + 1,00 + 1,00 + 1,00) / 4 = 1,00 (100%).
- Điểm cải thiện ước tính theo công thức Rubric: 7 x 1,00 = 7,0 / 7 điểm.

## 3 kết luận có số liệu sau Vòng 2

1. Tổng số lỗi phát hiện qua 2 lượt kiểm toàn nhóm giảm mạnh từ 134 lỗi (Vòng 1) xuống 18 lỗi (Vòng 2), tương đương giảm 86,6%.
2. Nhờ áp dụng DX-01 và cổng QC R_OCCLUDED, lỗi E8 giảm từ 59 ca ở Vòng 1 xuống còn 2 ca ở Vòng 2 (giảm 96,6%) và cả 2 ca đều được cổng QC bắt ngay tại K1.
3. Nhờ áp dụng DX-02 và R_DAY trước khi chuyền, lỗi E2 giảm từ 32 ca ở Vòng 1 xuống còn 3 ca tinh chỉnh nhẹ ở Vòng 2 (giảm 90,6%); đặc biệt L3 giảm từ 17 ca E2 nguồn T xuống còn 1 ca.

## Lưu ý

Báo cáo dùng để theo dõi tiến bộ quy trình và thao tác kỹ thuật, không dùng để xếp hạng cá nhân.
