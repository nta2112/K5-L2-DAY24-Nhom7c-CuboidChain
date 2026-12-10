# Báo cáo điểm yếu v0 · Nhom7c

- Người soạn: VietAnh (Audit Lead)
- Nguồn: `audit_log_r1.csv` (14 dòng, 14 lỗi tìm thấy sau lượt 3), lịch `schedule.csv`, `script_report.md`
- Bảng sinh bằng: `python ket-qua/gom_audit.py report ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --snapshots ket-qua/snapshots --round 1` (cách đếm giống `scripts/audit_report.py`, đối chiếu với `audit_report_r1.json`)
- **Phạm vi hiện tại:** nhật ký mới có dòng của **L1**. L2, L3, L4 chưa có dòng audit nên các ô của Phong (tác giả L2), VietAnh (tác giả L3) và DuyAnh (tác giả L4) đang bằng 0 **do chưa ghi**, không phải do không có lỗi. Gộp thêm nhật ký thì chạy lại lệnh trên để cập nhật.

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Số hộp `r1_*_T` | Lỗi / 10 hộp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| An (L1) | 0 | 1 | 2 | 1 | 0 | 0 | 1 | 0 | 5 | 79 | 0,63 |
| Phong (L2) | – | – | – | – | – | – | – | – | chưa có audit | 91 | – |
| VietAnh (L3) | – | – | – | – | – | – | – | – | chưa có audit | chưa có snapshot | – |
| DuyAnh (L4) | – | – | – | – | – | – | – | – | chưa có audit | chưa có snapshot | – |

Các lỗi còn lại trong 14 dòng của L1 có `nguon_loi = PL` (9 dòng: E8 = 7, E3 = 2). Đây là lỗi pre-label mà tác giả chưa sửa ở lượt 1, nên không tính vào Bảng 1.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm (K1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Phong (K1 của L1) | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 4 | 7 | 0 |
| VietAnh (K1 của L2) | – | – | – | – | – | – | – | – | chưa có audit L2 | – |
| DuyAnh (K1 của L3) | – | – | – | – | – | – | – | – | chưa có audit L3 | – |
| An (K1 của L4) | – | – | – | – | – | – | – | – | chưa có audit L4 | – |

> **Lưu ý về dữ liệu L1:** theo lịch, K1 của L1 là Phong, nhưng 7/7 dòng lượt 2 và 7/7 dòng lượt 3 trong nhật ký L1 ghi `nguoi_kiem = An` (ghi chú "tự kiểm theo phê duyệt GV"). Bảng 2 gán số bỏ lọt theo lịch nên dòng của Phong có thể không phản ánh đúng người đã kiểm. Nhóm cần xác nhận, rồi sửa cột `nguoi_kiem` hoặc ghi rõ ngoại lệ trong `session.md`.

## Mỗi người một điểm yếu, một hành động

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
| --- | --- | --- | --- |
| An | E3 chiếm 2/5 lỗi tác giả ở L1 (0,63 lỗi / 10 hộp). Thêm 2 ca E3 do pre-label để lọt ở xe xa (#15047, #15021) | Đối chiếu `l, w, h` với Bảng 4.3 và chạy `checks.py` (R_SIZE) trước khi lưu mọi hộp | Số E3 nguồn T của An trên 10 hộp ở vòng 2 giảm ≥ 50% (từ 0,25 xuống ≤ 0,13) |
| Phong | Với vai K1 của L1: K2 còn tìm ra 7 lỗi, trong đó E8 = 4/7 (cần xác nhận lại, xem lưu ý ở Bảng 2) | Rà cờ `occluded` cho mọi xe bằng ảnh camera, chạy R_OCCLUDED trước khi chuyền | Số lỗi E8 bỏ lọt khi Phong làm K1 vòng 2 (L4) bằng 0 |
| VietAnh | *(điền sau khi có audit L3 và L2, phải có số)* | | |
| DuyAnh | *(điền sau khi có audit L4 và L3, phải có số)* | | |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần (vòng 1) | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
| --- | --- | --- | --- |
| E8 | 7/14 (toàn bộ từ pre-label, 4 lỗi K1 bỏ lọt) | `[R-N7C-01]` ngưỡng che khuất 15–20% khó đo bằng mắt | *(Phong điền mã ĐX)* |
| E3 | 4/14 (2 do T, 2 do PL; tập trung ở xe xa > 30 m) | `[R-N7C-04]` kích thước Bảng 4.3 ± 15% | *(Phong điền mã ĐX)* |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
