# Memo Quyết Định Nghiệm Thu QC 5 - Nhom7c (Day 24)

## 1. Thông tin lô đã khóa

- Mã lô và nhóm: DAY24-Nhom7c (Lớp K5-L2)
- Task CVAT và nguồn manifest: L1 (#20), L2 (#45), L3 (#41), L4 (#36); manifest ket-qua/schedule.csv và ket-qua/schedule_r2.csv (SEED = 42, SHA256 danh sách frame: 7f804f9d037d2a91df4a9f14f0773774266a284205553a6a1f40fb05b1f51d05)
- Bộ snapshot v1 đã khóa (r2_L1..L4_K2.csv): tổng 426 cuboid trong 50 m (L1 = 79, L2 = 91, L3 = 93, L4 = 163), mã băm SHA256 gộp: 0d676a2371968d37105fcc0fff0f6d894cd4c1324615eab045669afb0ec5852c
- Phiên bản guideline: v1 (ket-qua/guideline_v1.md, đã áp dụng DX-01, DX-02, DX-03)
- Tổng số frame trong lô: 24 frame (6 frame mỗi phần việc)
- Đối chiếu phiên bản và phạm vi: Đã đối chiếu (yes)
- Người ký: DuyAnh (QA Lead) - Thời điểm: 2026-12-10 (sau khi hoàn tất Vòng 2)

## 2. Tổng hợp mẫu cuboid (ket-qua/qc5.csv)

- Phương pháp bốc mẫu: Ngẫu nhiên phân tầng có seed = 2026 trên bộ r2_L1..L4_K2.csv (mỗi hộp tính 1 lần theo mức lỗi cao nhất).
- Số cuboid duy nhất đã kiểm: 64 hộp (đạt hạn ngạch >= 60)
- Phân bổ theo phần việc: L1 = 16, L2 = 16, L3 = 16, L4 = 16 (phần việc ít nhất = 16 >= 10)
- Cuboid trong frame đông/khó (s04f27, s01f01, s02f08, s03f34): 22 hộp (đạt >= 6)
- Độ phủ lớp lớn và khoảng cách xa: có 5 hộp Truck/Bus (>= 1) và 35 hộp thuộc dải 30-50 m (đạt coverage = yes)
- Kết quả lỗi trên mẫu cuboid:
  - Lỗi nặng: 0/64
  - Lỗi chính: 0/64 (0,00%; khoảng tin cậy Wilson 95%: 0,0%-5,7%)
  - Lỗi nhẹ: 0/64
  - Cuboid chờ phân xử (ambiguous_pending): 0

## 3. Tổng hợp quét frame tìm E5 (ket-qua/qc5-frames.csv)

- Danh sách chốt trước: 4 frame (1 frame/phần việc, ưu tiên frame thưa hộp): L1 = s03f43, L2 = s03f47, L3 = s05f38, L4 = s04f02.
- Số frame đã quét: 4/4 (đạt >= 1 frame/phần việc)
- Số frame có E5 đã xác minh: 0/4
- Phát hiện E5 nặng (<= 30 m): 0
- Phát hiện E5 chính (> 30 đến 50 m): 0
- Phát hiện chờ phân xử: 0
- Hai CSV khớp phạm vi, không trùng, có bằng chứng theo luật: Có (yes)

## 4. Quyết định lô (đối chiếu Phiếu QC 5 - docs/qc5.html)

- Quyết định: **Release**
- Căn cứ theo thứ tự luật quyết định mục 8.5:
  1. Lỗi nặng trong mẫu cuboid = 0 và E5 nặng trong lượt quét frame = 0 (không rơi vào Rework).
  2. Hai file ket-qua/qc5.csv và ket-qua/qc5-frames.csv hợp lệ, khớp bộ v1, không mâu thuẫn (không Hold).
  3. Hạn ngạch mẫu đạt đủ: 64 >= 60 hộp, tối thiểu 16 >= 10 hộp/phần việc, 22 >= 6 hộp ở frame khó, đủ Truck/Bus và dải 30-50 m (không Hold).
  4. Tỷ lệ lỗi chính = 0/64 (0,00% <= 5%, không Rework). Lưu ý thống kê: với n = 64, khoảng tin cậy Wilson 95% là 0,0%-5,7%; muốn thu hẹp khoảng tin cậy cần tăng cỡ mẫu theo kế hoạch AQL (ISO 2859-1).
  5. Đã quét đủ 4/4 frame và không có ca chờ phân xử (pending = 0).
  6. Kết luận: Đạt chuẩn giao lô **Release** để chuyển sang bước đối chiếu Gold ẩn (T8).

## 5. Hiệu suất dây chuyền (mục 9.3)

- Tổng số cuboid hoàn thành trong bộ v1 (r2_L1..L4_K2.csv): 426 hộp.
- Tổng thời gian gán và kiểm của cả 2 vòng (theo khung lịch 45 phút Vòng 1 + 40 phút Vòng 2 = 85 phút): 426 x 60 / 85 = 300,7 cuboid/giờ (trung bình ~75,2 cuboid/giờ mỗi thành viên).
