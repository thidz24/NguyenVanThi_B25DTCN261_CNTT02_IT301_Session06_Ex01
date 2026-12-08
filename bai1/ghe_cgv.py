"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    # Kiểm tra kích thước: phải đúng kiểu int (loại bool, float, chuỗi) và nằm trong giới hạn
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    # Mỗi hàng được tạo bằng một biểu thức list mới ở mỗi vòng lặp nên các hàng không dùng chung
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    text = text.strip().upper()
    # Dạng hợp lệ: đúng một chữ cái A-Z rồi một số nguyên không dấu (chỉ chữ số ASCII)
    if (len(text) < 2 or not ("A" <= text[0] <= "Z")
            or not (text[1:].isascii() and text[1:].isdigit())):
        raise ValueError("Ghế không hợp lệ")
    row = ord(text[0]) - ord("A")   # A -> 0, B -> 1, ...
    col = int(text[1:]) - 1         # ghế đánh số từ 1 nên trừ 1
    if row >= len(hall) or not 0 <= col < len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row, col = parse_seat(hall, text)
    name = f"{chr(65 + row)}{col + 1}"  # tên ghế chuẩn, ví dụ "C5"
    if hall[row][col] == "X":
        raise ValueError(f"Ghế {name} đã có người đặt")
    hall[row][col] = "X"
    return name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row, col = parse_seat(hall, text)
    name = f"{chr(65 + row)}{col + 1}"
    if hall[row][col] == ".":
        raise ValueError(f"Ghế {name} chưa được đặt")
    hall[row][col] = "."
    return name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    total = 0
    free = 0
    for row in hall:  # duyệt mọi ô đúng một lần
        total += len(row)
        free += row.count(".")
    return free, total


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if k < 1:
        return None
    for r, row in enumerate(hall):
        run = 0  # số ghế trống liên tiếp đang đếm trong hàng này
        for c, cell in enumerate(row):
            run = run + 1 if cell == "." else 0
            if run == k:
                # khối kết thúc ở cột c, bắt đầu ở cột c - k + 1
                return f"{chr(65 + r)}{c - k + 2}", f"{chr(65 + r)}{c + 1}"
    return None
