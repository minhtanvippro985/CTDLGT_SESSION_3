# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 — Xem bảng: lựa chọn 1 hoặc 2  | . Không cần nhập thêm dữ liệu. | In danh sách có số thứ tự, theo dạng . Xếp hạng giảm dần; nếu doanh số bằng nhau thì giữ thứ tự trong bảng gốc. | Chưa có nhân viên nào. Lựa chọn không hợp lệ. |
| 2 — Cập nhật: lựa chọn 1 hoặc 2 ; mã nhân viên ; doanh số mới (chuỗi số nguyên dương, chỉ dùng khi chọn 1) | Chọn cộng doanh số hoặc xóa nhân viên. Mã được tìm không phân biệt hoa thường và bỏ khoảng trắng đầu/cuối. | Cộng: Đã cập nhật: <mã> \| <tên> \| <doanh số> triệu. Xóa: Đã xóa <mã> - <tên>. Còn <số lượng> nhân viên. | Lỗi: Không có nhân viên  Doanh số không phải số nguyên dương: Lỗi: Doanh số phải là số nguyên dương. Dữ liệu không hợp lệ không làm đổi bảng. Menu phụ sai: Lựa chọn không hợp lệ. |
| 3 — Cao nhất và thấp nhất | Không cần nhập thêm dữ liệu. | In Cao nhất và Thấp nhấtNếu bằng doanh số, chọn người xuất hiện trước trong bảng. | Bảng rỗng: Chưa có nhân viên nào. |
| 4 — Thống kê: lựa chọn 1 hoặc 2 ; ngưỡng KPI  | Chọn đếm nhân viên đạt KPI hoặc tính trung bình. | Đếm KPI: Đạt KPI triệu: nhân viên. Nhân viên có doanh số bằng ngưỡng cũng được tính. Trung bình: in một chữ số thập phân, dùng dấu phẩy, ví dụ Doanh số trung bình: 104,0 triệu. | Ngưỡng không phải số nguyên dương: Ngưỡng KPI phải là số nguyên dương. Bảng rỗng: Chưa có nhân viên nào. Menu phụ sai: Lựa chọn không hợp lệ. |
| Menu chính | Lựa chọn 1–5 . | 1–4 gọi chức năng tương ứng; 5 in Đã chốt bảng doanh số. Tạm biệt! rồi kết thúc. | Lựa chọn sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.; chương trình tiếp tục hiện menu. |

## 2. Luồng chương trình

1. Gọi make_staff() để tạo bảng làm việc; dữ liệu mẫu ban đầu không bị thay đổi.
2. Lặp: in menu chính, đọc lựa chọn rồi phân nhánh.
3. Với chức năng 1, 3 hoặc 4, kiểm tra bảng rỗng trước. Nếu rỗng, in Chưa có nhân viên nào.; nếu không, gọi menu phụ hoặc hàm nghiệp vụ tương ứng.
4. Chức năng 2 gọi thao tác cộng doanh số hoặc xóa nhân viên. Hàm nghiệp vụ tìm mã và kiểm tra dữ liệu; menu bắt ValueError, in Lỗi: ... rồi quay lại menu chính.
5. Các hàm nghiệp vụ chỉ nhận dữ liệu, xử lý và trả kết quả hoặc báo ValueError; việc nhập và in thuộc về main.py.
6. Nếu lựa chọn menu không hợp lệ, in đúng thông báo rồi tiếp tục vòng lặp. Nếu chọn 5, in lời chào và thoát.

Mã giả:

text
staff = make_staff()
lặp:
    in menu chính
    choice = nhập lựa chọn
    match choice:
        1: nếu bảng rỗng thì báo; nếu không thì gọi menu xem bảng
        2: gọi menu cập nhật
        3: nếu bảng rỗng thì báo; nếu không thì in cao nhất và thấp nhất
        4: nếu bảng rỗng thì báo; nếu không thì gọi menu thống kê
        5: in lời chào và kết thúc vòng lặp
        trường hợp khác: in lỗi lựa chọn


## 3. Xếp hạng: sort() hay sorted()

 sắp xếp trực tiếp danh sách gọi nó, nên thứ tự bảng gốc bị thay đổi. Nó không tạo một danh sách kết quả mới; tuy nhiên, có thể cần bộ nhớ phụ tối đa O(n) trong trường hợp xấu nhất.

trả về một danh sách mới, vì vậy giữ nguyên thứ tự của staff. Danh sách kết quả cần O(n) bộ nhớ bổ sung. 

Chọn sorted() vì yêu cầu không được làm thay đổi bảng gốc khi xem xếp hạng. Dùng khóa doanh số, ví dụ key=lambda person: person[2], và reverse=True để xếp giảm dần.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n): khởi tạo cao nhất/thấp nhất bằng nhân viên đầu tiên, sau đó so sánh mỗi nhân viên còn lại một lần. | O(1): chỉ giữ tham chiếu đến hai nhân viên hiện tại. |
| Sắp xếp rồi lấy đầu, cuối | O(n log n): phải xếp toàn bộ n nhân viên trước khi lấy hai đầu. | O(n) nếu tạo danh sách mới bằng sorted(); sort() cũng có thể dùng tới O(n) bộ nhớ phụ trong Timsort. |

Với bảng rỗng, trả về (None, None) trước khi truy cập phần tử đầu tiên. Khi duyệt, chỉ thay người cao nhất nếu doanh số lớn hơn nghiêm ngặt và chỉ thay người thấp nhất nếu doanh số nhỏ hơn nghiêm ngặt. Vì vậy, người đứng trước được giữ lại khi có doanh số bằng nhau.