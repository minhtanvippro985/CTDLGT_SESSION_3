"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    for number, person in enumerate(rows, start=1):
        print(f"{number}. {format_staff(person)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()

    match choice:
        case "1":
            print_rows(staff)
        case "2":
            print_rows(ranking(staff))
        case _:
            print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()

    match choice:
        case "1":
            code = input("Mã nhân viên: ")
            amount_text = input("Doanh số đơn mới (triệu): ")
            try:
                person = add_sales(staff, code, amount_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã cập nhật: {format_staff(person)}")
        case "2":
            code = input("Mã nhân viên: ")
            try:
                person = remove_staff(staff, code)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(
                    f"Đã xóa {person[0]} - {person[1]}. "
                    f"Còn {len(staff)} nhân viên."
                )
        case _:
            print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()

    match choice:
        case "1":
            threshold_text = input("Ngưỡng KPI (triệu): ")
            try:
                count = count_kpi(staff, threshold_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                threshold = threshold_text.strip()
                print(
                    f"Đạt KPI {threshold} triệu: "
                    f"{count}/{len(staff)} nhân viên."
                )
        case "2":
            average = average_sales(staff)
            if average is None:
                print(EMPTY)
            else:
                formatted_average = f"{average:.1f}".replace(".", ",")
                print(f"Doanh số trung bình: {formatted_average} triệu.")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                if not staff:
                    print(EMPTY)
                else:
                    view_menu(staff)
            case "2":
                update_menu(staff)
            case "3":
                if not staff:
                    print(EMPTY)
                else:
                    best, worst = best_and_worst(staff)
                    print(f"Cao nhất: {format_staff(best)}")
                    print(f"Thấp nhất: {format_staff(worst)}")
            case "4":
                if not staff:
                    print(EMPTY)
                else:
                    stats_menu(staff)
            case "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
    
