"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    """In danh sách mẫu theo thứ tự hiện có."""
    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def add_template_from_input(templates):
    """Nhận mẫu, thêm nếu hợp lệ và hiển thị lỗi nếu có."""
    text = input("Mẫu in: ")
    try:
        add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def check_template_from_input():
    """Menu phụ kiểm tra mẫu ở chế độ đúng/sai hoặc chi tiết lỗi."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Mẫu in: ")
    error = check_template(text)
    if mode == "1":
        print("Hợp lệ" if is_balanced(text) else "Không hợp lệ")
    elif error is None:
        print("Hợp lệ")
    else:
        print(error)


def main():
    """Vòng lặp menu chính; dữ liệu sai không làm dừng chương trình."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_templates(templates)
        elif choice == "2":
            add_template_from_input(templates)
        elif choice == "3":
            check_template_from_input()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
