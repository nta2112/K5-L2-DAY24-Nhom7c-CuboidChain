# Phiên thực hành Day 24 - Nhom7c

- Mã nhóm: Nhom7c
- Lớp: K5-L2
- Fork Public: https://github.com/nta2112/K5-L2-DAY24-Nhom7c-CuboidChain
- SEED: 42
- SHA256 danh sách frame (local/frames.txt): 7f804f9d037d2a91df4a9f14f0773774266a284205553a6a1f40fb05b1f51d05
- Cấu hình PointPillars chung: d14_110/best_config.json (passes=4, score_thr=0.1, range_m=50.0, size_pad_m=0.1)
- Ghi chú vận hành online: Nhóm làm việc trực tuyến và đã được giảng viên chấp thuận cho từng thành viên tự thực hiện đủ 2 lượt kiểm (K1 và K2) trên phần việc của mình. Nhóm vẫn giữ cấu trúc lịch chuyền schedule.csv, schedule_r2.csv và xuất đủ 3 snapshot (T, K1, K2) cho mỗi vòng.

## 1. Thành viên và vai phụ trách

| STT | Bí danh | Vai phụ trách cố định | Phần việc làm Tác giả |
| --- | --- | --- | --- |
| 1 | An | Script Lead (kiêm Điều phối) | L1 |
| 2 | Phong | Guideline Owner | L2 |
| 3 | VietAnh | Audit Lead | L3 |
| 4 | DuyAnh | QA Lead | L4 |

## 2. Bảng phần việc và lịch chuyền Vòng 1 (schedule.csv)

| Phần việc | 6 Frame được giao | Task ID CVAT | Tác giả (Lượt 1) | K1 (Lượt 2) | K2 (Lượt 3) |
| --- | --- | --- | --- | --- | --- |
| L1 | s02f06 s01f47 s03f43 s04f37 s04f27 s04f05 | #20 (D14-DAY24-NHOM7C-L1-A) | An | Phong | VietAnh |
| L2 | s01f07 s03f47 s01f17 s02f15 s05f14 s01f01 | #45 (D14-DAY24-NHOM7C-L2-A) | Phong | VietAnh | DuyAnh |
| L3 | s05f38 s04f01 s03f57 s02f47 s03f05 s02f08 | #41 (D14-DAY24-NHOM7C-L3-VIETANH-A) | VietAnh | DuyAnh | An |
| L4 | s03f34 s05f32 s05f13 s02f14 s04f02 s01f40 | #36 (D14-DAY24-NHOM7C-L4-A) | DuyAnh | An | Phong |

## 3. Thay đổi Vòng 2 (schedule_r2.csv)

- Nội dung điều chỉnh Vòng 2 (Guideline v1): Siết kích thước Car, Truck, Bus, Cyclist về đúng khoảng chuẩn Bảng 4.3, rà đáy sát ground_z và chạy cổng QC ket-qua/checks.py (8 luật, thêm R_OCCLUDED) trước khi chuyển lượt.
- Lịch chuyền Vòng 2: Giữ nguyên Tác giả và 6 frame mỗi phần việc, đổi chỗ K1 và K2 (lưu tại ket-qua/schedule_r2.csv):
  - L1: T = An, K1 = VietAnh, K2 = Phong
  - L2: T = Phong, K1 = DuyAnh, K2 = VietAnh
  - L3: T = VietAnh, K1 = An, K2 = DuyAnh
  - L4: T = DuyAnh, K1 = Phong, K2 = An
- Mốc khóa bản v1 (r2_L1..L4_K2.csv, tổng 426 hộp) trước QC 5 - SHA256: 0d676a2371968d37105fcc0fff0f6d894cd4c1324615eab045669afb0ec5852c
