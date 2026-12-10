# TEAM - Day 24

- Mã nhóm: Nhom7c
- Lớp: K5-L2

Dùng bí danh hoặc mã vai. Điền lịch theo từng vòng. T là tác giả, K1 và K2 là hai người kiểm khác nhau.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | An | Phong | VietAnh | VietAnh | Phong |
| L2 | Phong | VietAnh | DuyAnh | DuyAnh | VietAnh |
| L3 | VietAnh | DuyAnh | An | An | DuyAnh |
| L4 | DuyAnh | An | Phong | Phong | An |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | Phong |
| Gom audit và snapshot | VietAnh |
| Sprint script (kiêm Điều phối) | An |
| Nghiệm thu QC 5 | DuyAnh |

Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2. Đưa phần tự đánh giá và số liệu vào báo cáo riêng của nhóm.

| Thành viên | Một việc đã làm (vòng 1) | Một thay đổi sẽ thử ở vòng 2 |
| --- | --- | --- |
| An | Gán và tự kiểm L1 (từ 174 còn 79 hộp), viết checks.py 8 luật (recall vòng 1 toàn nhóm 84,3%) | Chạy cổng QC checks.py trước khi lưu và rà lại kích thước Bảng 4.3, thuộc tính occluded cho mọi xe |
| Phong | Viết guideline v0, gán và kiểm L2 trên task #45 (181 còn 91 hộp), lập cr_form.csv và guideline v1 | Rà toàn bộ xe xa có kích thước ngắn hơn ngưỡng Bảng 4.3 (E3) và kiểm cờ R_OCCLUDED trước khi chuyền |
| VietAnh | Gán và kiểm L3 trên task #41 (187 còn 93 hộp), viết gom_audit.py và tổng hợp member_report v0, v1 | Sửa hết frame s04f01, hạ đáy sát ground_z cho các hộp E2 và bật occluded cho xe bị che (E8) trước khi chuyền |
| DuyAnh | Gán và kiểm L4 trên task #36 (191 còn 163 hộp), thực hiện bốc mẫu QC 5 và tổng hợp quyết định lô | Căn lại tâm hộp theo cụm điểm nổi ở view Top để giảm lỗi E7 và chạy R_CENTER_OFFSET trước khi lưu |
