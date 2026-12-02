"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ  2.  voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()

    match choice:
        case "1":
            if not vouchers:
                print("Lô voucher đang trống.")
                return

            for index, (code, value) in enumerate(vouchers, start=1):
                print(f"{index}. {code} | {value}k")
            print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
        case "2":
            try:
                count = int(input("Số voucher muốn xem: ").strip())
                if count <= 0:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return

            if not vouchers:
                print("Lô voucher đang trống.")
                return

            recent_vouchers = list(reversed(vouchers[-count:]))
            for index, (code, value) in enumerate(recent_vouchers, start=1):
                print(f"{index}. {code} | {value}k")
        case _:
            print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()

    match choice:
        case "1":
            duplicates = find_duplicates_v1(vouchers)
        case "2":
            duplicates = find_duplicates_v2(vouchers)
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    if not duplicates:
        print("Không có mã trùng.")
        return

    formatted = ", ".join(
        f"{code} ({count} lần)" for code, count in duplicates
    )
    print(f"Mã trùng: {formatted}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_v1 = None
    previous_v2 = None

    for n, v1_ms, v2_ms in benchmark(SIZES):
        row = f"{n} | {v1_ms:.1f} | {v2_ms:.1f}"
        if previous_v1 is not None and previous_v2 is not None:
            ratio_v1 = v1_ms / previous_v1 if previous_v1 else 0
            ratio_v2 = v2_ms / previous_v2 if previous_v2 else 0
            row = (
                f"{n} | {v1_ms:.1f} (x{ratio_v1:.1f})"
                f" | {v2_ms:.1f} (x{ratio_v2:.1f})"
            )
        print(row)
        previous_v1 = v1_ms
        previous_v2 = v2_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                view_menu(vouchers)
            case "2":
                code_text = input("Mã voucher: ").strip().upper()
                value_text = input("Giá trị (nghìn đồng): ").strip()
                try:
                    issued = issue(vouchers, code_text, value_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    print(
                        f"Đã phát {issued[0]} trị giá {issued[1]}k. "
                        f"Lô có {len(vouchers)} voucher."
                    )
            case "3":
                duplicate_menu(vouchers)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã khóa lô voucher. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()