# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:**

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | 2 LinkedQueue | enqueue, dequeue O(1); kiểm tra trùng O(n) | Đến trước phục vụ trước, mỗi mức ưu tiên một hàng | list: pop(0) phải dồn phần tử, O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 hàng + biến đếm _lien_tiep | goi_xe O(1) | Xe pin yếu đi trước mà xe thường không bị bỏ đói | Một hàng sắp theo pin: chèn O(n), xe thường có thể chờ mãi |
| Xe rời hàng chờ (FR-07) | roi_hang trên chuỗi nút | O(n) | Phải dò tìm, nối lại liên kết O(1) | Lấy hết ra rồi xếp lại: rườm rà, tốn thêm bộ nhớ |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list + 2 LinkedStack | đặt/huỷ O(n); push/pop O(1) | Thao tác sau cùng được hoàn tác trước; chỉ lưu thao tác | Lưu bản sao list sau mỗi bước: tốn O(n) bộ nhớ mỗi thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append O(1) | Tự bỏ xe cũ nhất khi đầy | list: phải tự cắt, pop(0) |
| Tính tiền theo bậc (FR-08) | list các tuple + đệ quy | O(b) lần gọi, b là số bậc; slicing làm O(b²) | Đúng với mọi bảng giá | Vòng lặp: đề cấm; viết cứng 10, 20: sai với bảng khác |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Có tail nên nối thẳng vào cuối. |
| LinkedQueue.dequeue | O(1) | Chỉ dời head sang nút kế. |
| LinkedQueue.roi_hang | O(n) | Giá trị cần bỏ có thể ở cuối hoặc không có. |
| LichSac.huy_lich | O(n) | in, index và pop đều phải duyệt hoặc dịch phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | insert giữa list phải dịch các phần tử phía sau. |
| TramSac.xe_den | O(n) | to_list và tìm trùng ở cả hai hàng. |
| TramSac.goi_xe | O(1) | Chỉ dequeue một lần và cập nhật biến đếm. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
(SỐ ĐO CỦA MÁY CHẠY THỬ, Python 3.12 - thay bằng số trên máy bạn)
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 27.2 | 2.2 | 0.4
40000 | 116.0 | 4.5 | 0.7
80000 | 473.1 | 8.4 | 1.5

```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi n gấp đôi, cột list.pop(0) tăng khoảng 4 lần vì mỗi lần pop(0) phải dồn các phần tử còn lại, tổng cộng O(n²). LinkedQueue và deque tăng khoảng 2 lần vì mỗi lần lấy là O(1), tổng O(n). deque nhanh nhất vì được viết bằng C. VoltGo không nên dùng list.pop(0); đề yêu cầu tự cài nên dùng LinkedQueue, còn dự án thật có thể dùng deque.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt mỗi phiên một lần; list rỗng trả 0. |
| ai_bo_phien_xong | Sai | O(n²) | Vừa duyệt vừa remove: bỏ sót phiên liền sau, sửa luôn đầu vào. |
| ai_dem_luot | Đúng kết quả | O(n²) | Mỗi biển số mới lại gọi count() và dựng lại list đã đếm. |
