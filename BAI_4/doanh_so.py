"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng cửa hàng Thế Giới Di Động (TGDĐ) Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""

    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương sai báo ValueError"""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Nhân viên có mã code hoặc None."""
    code = code.stript().upper()
    for person in staff: 
        if person[0].strip().upper() == code:
            return person
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó. Lỗi (bảng giữ nguyên):
    "Không có nhân viên <MÃ>", "Doanh số phải là số nguyên dương"."""
    person = find_staff(staff, code)
    if person is None:
        raise ValueError(f"Khong co nhan vien {code.strip().upper()}")
    amount = parse_positive(amount_text , "Doanh so phai la so duong")
    person[2] += amount
    return person


def remove_staff(staff, code):
    person = find_staff(staff , code)
    if person is None:
        raise ValueError(f"Khong co nhan vien {code.strip().upper()}")
    staff.remove(person)
    return person


def ranking(staff):
    """List mới xếp doanh số giảm dần; bằng nhau giữ thứ tự trong bảng; không làm đổi thứ tự của staff."""
    return sorted(staff, key=lambda person: person[2], reverse=True)

def best_and_worst(staff):
    if not staff:
        return None,None
    best = worst = staff[0]
    for person in staff[1:]:
        if person[2] > best[2]:
            best = person
        if person[2] < worst[2]:
            worst = person
    return best , worst


def count_kpi(staff, threshold_text):
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    return sum(1 for person in staff if person[2] >= threshold)


def average_sales(staff):
    if not staff:
        return None
    return sum(person[2] for person in staff) / len(staff)