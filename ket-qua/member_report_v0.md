# Báo cáo điểm yếu v0 - Nhom7c

- Người soạn: VietAnh (Audit Lead)
- Nguồn: ket-qua/audit_log_r1.csv (134 dòng, 134 lỗi tìm thấy sau lượt 3; L1 = 14, L2 = 8, L3 = 64, L4 = 48), ket-qua/schedule.csv, ket-qua/script_report.md
- Đối chiếu công cụ: scripts/audit_report.py (ket-qua/audit_report_r1.json) và ket-qua/gom_audit.py.

## Bảng 1 - Mã lỗi x tác giả (nguon_loi = T)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Số hộp r1_*_T | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| An (L1) | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 0 | 5 | 79 | 0,63 |
| Phong (L2) | 1 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 4 | 91 | 0,44 |
| VietAnh (L3) | 3 | 17 | 1 | 0 | 0 | 9 | 1 | 0 | 31 | 102 | 3,04 |
| DuyAnh (L4) | 2 | 3 | 1 | 0 | 0 | 2 | 5 | 0 | 13 | 165 | 0,79 |
| Tổng nhóm | 6 | 21 | 7 | 1 | 0 | 11 | 7 | 0 | 53 | 437 | 1,21 |

Các lỗi còn lại (81/134 dòng) có nguon_loi = PL (E8 = 59, E2 = 11, E3 = 8, E7 = 3), là lỗi tồn từ pre-label mà tác giả chưa sửa hết ở lượt 1.

## Bảng 2 - Lỗi bị bỏ lọt x người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm K1 (theo lịch) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (nguon_loi = K1) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Phong (K1 của L1) | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 4 | 7 | 0 |
| VietAnh (K1 của L2) | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 1 | 3 | 0 |
| DuyAnh (K1 của L3) | 1 | 8 | 2 | 0 | 0 | 2 | 1 | 11 | 25 | 0 |
| An (K1 của L4) | 0 | 1 | 2 | 0 | 0 | 0 | 2 | 14 | 19 | 0 |
| Tổng nhóm | 1 | 9 | 8 | 0 | 0 | 2 | 4 | 30 | 54 | 0 |

Ghi chú vận hành online: Nhóm làm trực tuyến và được giảng viên chấp thuận cho từng thành viên tự kiểm đủ 2 lượt K1 và K2 trên phần việc của mình. Bảng 2 vẫn tổng hợp theo ánh xạ K1 của schedule.csv (giống scripts/audit_report.py) và đã ghi rõ ngoại lệ này trong ket-qua/session.md.

## Mỗi người một điểm yếu, một hành động (chốt trước Vòng 2)

| Thành viên | Điểm yếu (có số liệu Vòng 1) | Hành động đo được ở Vòng 2 | Chỉ số và mục tiêu kiểm tra Vòng 2 |
| --- | --- | --- | --- |
| An | Lỗi tác giả 0,63 lỗi/10 hộp (5/79 hộp), trong đó E3 chiếm 2/5 lỗi và còn 2 ca E3 xe xa từ pre-label | Đối chiếu l, w, h theo chuẩn Bảng 4.3 và chạy checks.py (R_SIZE, R_OCCLUDED) trước khi lưu | Lỗi nguồn T của An trên 10 hộp giảm >= 50% (từ 0,63 xuống <= 0,32) |
| Phong | E3 chiếm 3/4 lỗi tác giả ở L2 (0,33 lỗi E3/10 hộp, tổng 0,44 lỗi/10 hộp) | Rà toàn bộ hộp Car có chiều ngắn hơn ngưỡng Bảng 4.3 (l < 3,80 m, w < 1,70 m) ở xe xa > 25 m | Số lỗi E3 nguồn T của Phong trên 10 hộp giảm >= 50% (từ 0,33 xuống <= 0,16) |
| VietAnh | Lỗi tác giả 3,04 lỗi/10 hộp (31/102 hộp), nổi bật nhất là E2 (17/31 ca) và E6 (9/31 ca) ở s04f01 | Kiểm view Side hạ đáy sát ground_z và chạy checks.py (R_DAY, R_PTS) trước khi chuyền | Lỗi nguồn T của VietAnh trên 10 hộp giảm >= 75% (từ 3,04 xuống <= 0,76) |
| DuyAnh | Lỗi tác giả 0,79 lỗi/10 hộp (13/165 hộp), nhiều nhất là E7 lệch tâm (5/13 ca) và E2 (3/13 ca) | Căn tâm hộp theo cụm điểm nổi ở view Top và chạy R_CENTER_OFFSET, R_DAY trước khi lưu | Lỗi nguồn T của DuyAnh trên 10 hộp giảm >= 50% (từ 0,79 xuống <= 0,39) |

## Lỗi lặp lại cả nhóm và đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần Vòng 1 | Quy tắc liên quan | Mã đề xuất trong cr_form.csv |
| --- | ---: | --- | --- |
| E8 | 59/134 (44,0%) | R-N7C-01 (ngưỡng che khuất khó ước lượng bằng mắt) | DX-01 (da_duyet) |
| E2 | 32/134 (23,9%) | R-N7C-04 (đáy chạm mặt đường <= 0,30 m) | DX-02 (da_duyet) |
| E3 | 15/134 (11,2%) | R-N7C-04 (kích thước chuẩn Bảng 4.3 ở xe xa) | DX-03 (da_duyet) |
| E6 | 11/134 (8,2%) | R-N7C-02 (lọc hộp ma ego và lùm cây từ pre-label) | DX-04 (cho_duyet) |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp dựa trên số liệu thao tác, không dùng để xếp hạng thành viên.
