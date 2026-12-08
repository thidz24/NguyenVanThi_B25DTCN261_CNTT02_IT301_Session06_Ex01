"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:  # hết dữ liệu nhập thì thoát êm
            break
        if choice == "1":
            # Xem sơ đồ và số ghế trống
            free, total = free_count(hall)
            print(render(hall))
            print(f"Còn trống {free}/{total} ghế")
        elif choice in ("2", "3"):
            # Đặt hoặc hủy ghế; mọi lỗi nghiệp vụ chỉ in ra rồi quay lại menu
            text = input("Ghế (ví dụ C5): ")
            try:
                if choice == "2":
                    print(f"Đã đặt ghế {book(hall, text)}.")
                else:
                    print(f"Đã hủy ghế {cancel(hall, text)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            text = input("Số người: ").strip()
            try:
                k = int(text)
                if not 1 <= k <= 10:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                continue
            block = find_block(hall, k)
            if block is None:
                print("Không còn đủ ghế liền nhau.")
            else:
                print(f"Gợi ý: {block[0]} đến {block[1]}")
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
