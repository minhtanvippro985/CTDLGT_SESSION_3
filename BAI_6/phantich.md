# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | string 1, 2 | Hiển thị danh sách , Xem gần nhất: in tối đa k giao dịch, mới nhất trước |  không phải số nguyên dương |
| 2 | Loại giao dịch (chuỗi THU/CHI) và số tiền | Thêm giao dịch vào cuối sổ với mã tự sinh| Loại không hợp lệ, số tiền không hợp lệ hoặc chi vượt số dư |
| 3 (2 báo cáo) | 1 xem tổng thu/chi/số dư hoặc 2 xem top 3 khoản chi | In tổng thu, tổng chi, số dư; hoặc in tối đa 3 khoản chi | Không có khoản chi: Chưa có khoản chi nào. Khoản chi bằng nhau giữ thứ tự trong sổ |
| 4 | Không nhập; chương trình dùng n = 20.000 | In thời gian tính số dư  | |
| Menu chính, menu phụ | Lựa chọn 1 đến 5 | gọi chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

Tạo sổ quỹ ban đầu bằng make_book()
Hiện menu chính và đọc lựa chọn trong vòng lặp
Nếu chọn xem sổ, gọi menu phụ. Khi xem toàn bộ, tính danh sách số dư bằng running_balances() một lần rồi in cùng từng giao dịch
Nếu ghi giao dịch, đọc loại và số tiền, gọi add_tx()
Nếu chọn báo cáo, gọi totals() hoặc top_expenses()
Nếu đo hiệu năng, gọi benchmark() với ba kích thước đã cho
Nếu chọn thoát, in số dư cuối bằng money(balance(book)) và kết thúc

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 | O(n^2) | 800.020.000 lần xử lý |
| Một lượt duyệt | N  | O(n) |  40.000 lần xử lý. Một lần balance() với 40.000 giao dịch đo được khoảng 1,34 ms |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 |0,71 |173.016 |
| 40.000 |1,34 |351.064 |
| 80.000 | 2,64| 711.960|

Nhận xét:
khi n x 2
thời gian tăng khoảng 1,89 lần rồi 1,98 lần; kích thước list tăng khoảng 2,03 lần mỗi lần