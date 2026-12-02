"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit
import re

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    if not isinstance(code_text, str) or re.fullmatch(r"LZ[A-Za-z0-9]{6}", code_text) is None:
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        value = int(value_text)
    except TypeError, ValueError:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 ") from None

    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 ")

    voucher = [code_text, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    return sum(voucher[1] for voucher in vouchers)


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    duplicates = []
    checked_codes = []

    for voucher in vouchers:
        code = voucher[0]
        if code not in checked_codes:
            checked_codes.append(code)
            count = sum(1 for item in vouchers if item[0] == code)
            if count >= 2:
                duplicates.append((code, count))

    duplicates.sort()
    return duplicates


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    counts = {}
    for voucher in vouchers:
        code = voucher[0]
        counts[code] = counts.get(code, 0) + 1

    duplicates = [(code, count) for code, count in counts.items() if count >= 2]
    duplicates.sort()
    return duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        v1_ms = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number) * 1000
        v2_ms = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number) * 1000
        results.append((n, v1_ms, v2_ms))
    return results