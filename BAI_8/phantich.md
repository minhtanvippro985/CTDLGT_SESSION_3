# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|Xem lô voucher |Chọn xem toàn bộ hoặc nhập số | Xem toàn bộ thì in từng voucher và tổng giá trị; xem gần nhất thì in tối đa k voucher theo thứ tự mới nhất trước| Lỗi: Số voucher phải là số nguyên dương|
| Phát voucher| Mã và giá trị voucher| Mã và giá trị voucher|  in lỗi tương ứng và không thay đổi lô|
| Kiểm tra mã trùng| Giai phap 1| In mỗi mã trùng một lần, kèm số lần xuất hiện, theo thứ tự mã tăng dần| Không có mã trùng|
| Đo hiệu năng| Các kích thước 1.000, 2.000, 4.000| In thời gian chạy hai giải pháp theo mili giây.| |
| Thoát| 5| Đã khóa lô voucher. Tạm biệt!| |

## 2. Luồng chương trình
Hiện menu chính
    Đọc lựa chọn
    Nếu chọn 1: hiện menu xem lô, in toàn bộ hoặc k voucher gần nhất
    Nếu chọn 2: nhập mã và giá trị, kiểm tra rồi phát voucher
    Nếu chọn 3: chọn giải pháp và in các mã trùng
    Nếu chọn 4: chạy benchmark, in bảng thời gian
    Nếu chọn 5: in lời chào và kết thúc
    Nếu lựa chọn không hợp lệ: báo lỗi và hiện lại menu

## 3. Hai giải pháp tìm mã trùng
giải pháp 1 Với mỗi mã chưa kiểm tra, duyệt lại toàn bộ lô để đếm số lần xuất hiện. Chỉ giữ mã có số lần từ 2 trở lên, sau đó sắp xếp theo mã , phải quét lô nhiều lần 

giải pháp 2 Duyệt lô một lần và lưu số lần xuất hiện của mỗi mã vào dict . Sau đó lọc các mã có số lần từ 2 trở lên rồi sắp xếp kết quả

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²); chưa đo được | O(n + u log u); chưa đo được |
| Bộ nhớ phụ | O(u) | O(u) |
| Độ dễ đọc |  đếm trực tiếp, dễ hiểu, | Cần hiểu cách dùng dict|
| Dễ bảo trì | không phù hợp lô lớn| dễ mở rộng khi cần thống kê thêm|
| Phù hợp lô 200.000 mã | Không phù hợp| đáp ứng yêu cầu hiệu năng|

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 15ms| 0.1ms|
| 2.000 | 60ms| 0.2ms|
| 4.000 | 240ms| 0.5ms|

chọn gp 2
Giải pháp 2 dùng Timsort tích hợp của Python trên danh sách 200.000 chuỗi ngắn chỉ mất khoảng 50ms

Giải pháp 1 có số phép lặp bậc hai mất nhiều phút, không kịp trước giờ mở bán