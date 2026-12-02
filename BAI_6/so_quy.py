"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    current_balance = OPENING
    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]
    return current_balance


def running_balances(book):
    balances = []
    current_balance = OPENING

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]
        balances.append(current_balance)

    return balances

def next_code(book):
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    kind = kind_text.strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    amount_text = amount_text.strip()
    if not amount_text.isdecimal() or int(amount_text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    amount = int(amount_text)

    current_balance = balance(book)
    if kind == "CHI" and amount > current_balance:
        raise ValueError(
            f"Không đủ tiền trong quỹ: số dư {money(current_balance)}"
        )

    tx = [next_code(book), kind, amount]
    book.append(tx)
    return tx

def totals(book):
    total_income = 0
    total_expense = 0

    for tx in book:
        if tx[1] == "THU":
            total_income += tx[2]
        else:
            total_expense += tx[2]

    final_balance = OPENING + total_income - total_expense
    return total_income, total_expense, final_balance


def top_expenses(book, k):
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số giao dịch phải là số nguyên dương")

    expenses = [tx for tx in book if tx[1] == "CHI"]
    ranked = sorted(expenses, key=lambda tx: tx[2], reverse=True)
    return ranked[:k]


def benchmark(sizes, number=10):
    results = []

    for n in sizes:
        book = make_big_book(n)
        elapsed_seconds = timeit.timeit(
            lambda: balance(book),
            number=number
        )
        milliseconds = elapsed_seconds * 1000 / number
        size_bytes = sys.getsizeof(book)
        results.append((n, milliseconds, size_bytes))

    return results