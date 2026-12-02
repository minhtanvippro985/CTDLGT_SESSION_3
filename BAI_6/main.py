"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"

def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    match choice:
        case "1":
            balances = running_balances(book)
            for tx, current_balance in zip(book, balances):
                print( f"{format_tx(tx)} | "f"số dư {money(current_balance)}")
        case "2":
            k_text = input("Số giao dịch: ").strip()
            if not k_text.isdecimal() or int(k_text) <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
            else:
                k = int(k_text)
                recent = book[-k:]
                for tx in reversed(recent):
                    print(format_tx(tx))
        case _:
            print("Lựa chọn không hợp lệ.")

def add_menu(book):
    kind_text = input("Loại : ")
    amount_text = input("Số tiền : ")

    try:
        tx = add_tx(book, kind_text, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
    else:
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")

def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()

    match choice:
        case "1":
            total_income, total_expense, current_balance = totals(book)
            print(f"Tổng thu: {money(total_income)} | " f"Tổng chi: {money(total_expense)} | "f"Số dư: {money(current_balance)}")
        case "2":
            expenses = top_expenses(book, 3)
            if not expenses:
                print("Chưa có khoản chi nào.")
            else:
                for number, tx in enumerate(expenses, start=1):
                    print(f"{number}. {format_tx(tx)}")
        case _:
            print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    print("n | tính số dư | getsizeof list sổ ")
    previous_ms = None

    for n, elapsed_ms, size_bytes in benchmark(SIZES):
        time_label = f"{elapsed_ms:.2f}"
        if previous_ms is not None:
            time_label += f" (x{elapsed_ms / previous_ms:.1f})"

        print(f"{n} | {time_label} | {size_bytes}")
        previous_ms = elapsed_ms


def main():
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                view_menu(book)
            case "2":
                add_menu(book)
            case "3":
                report_menu(book)
            case "4":
                benchmark_menu()
            case "5":
                print(f"Chốt ca với số dư {money(balance(book))}. ")
                break
            case _:
                print("vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()