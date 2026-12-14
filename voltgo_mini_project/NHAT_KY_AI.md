# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | | | |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | [] → 0 | Đúng yêu cầu tính tổng mọi phiên, O(n). |
| ai_bo_phien_xong | Loại bỏ, viết lại bo_phien_xong | trạng thái [A: xong, B: xong, C: dang_sac] → trả [B, C], ds_phien còn 2 phần tử | Bỏ sót B và làm thay đổi đầu vào. |
| ai_dem_luot | Giữ (lưu ý chậm) | [A, B, A] → [(A, 2), (B, 1)]; n = 2000/4000/8000 biển khác nhau mất khoảng 47/188/760 ms | Kết quả đúng; O(n²), chấp nhận được với số lượt trong một ngày. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Mã AI gợi ý (khi chưa có starter kit): `print(f"... {dinh_dang_tien(tien)}đ")`.
- Lỗi: `dinh_dang_tien` có sẵn đã trả về chữ "đ", nên in ra `137.500đđ`.
- Dữ liệu thử: chọn 9, nhập 35, so cả dòng. Bộ test công khai không bắt được vì nó chỉ tìm chuỗi con.
- Cách sửa: bỏ chữ "đ" thừa trong main.py.
