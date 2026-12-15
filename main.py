from xem_tiep import MAX_NAME_LEN, make_list


def print_menu() -> None:
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def is_valid_name(name: str) -> bool:
    return 1 <= len(name) <= MAX_NAME_LEN


def main() -> None:
    watch_list = make_list()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(watch_list.to_text())
            print(f"Có {len(watch_list)} chương trình")

        elif choice == "2":
            name = input("Tên chương trình: ").strip()
            if not is_valid_name(name):
                print(f"Tên chương trình không hợp lệ (1-{MAX_NAME_LEN} ký tự).")
                continue

            removed_oldest = watch_list.watch(name)
            print(f"Đang xem: {name}.")
            if removed_oldest is not None:
                print(f"Đã bỏ chương trình cũ nhất: {removed_oldest}.")

        elif choice == "3":
            current_show = watch_list.continue_watching()
            if current_show is not None:
                print(f"Đang xem tiếp: {current_show}.")
            else:
                print("Danh sách Xem tiếp đang trống.")

        elif choice == "4":
            name = input("Tên chương trình: ").strip()
            if is_valid_name(name) and watch_list.remove(name):
                print(f"Đã xóa khỏi danh sách Xem tiếp: {name}.")
            else:
                print(f"Không tìm thấy chương trình {name} trong danh sách Xem tiếp.")

        elif choice == "5":
            print("Cảm ơn đã sử dụng FPT Play.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()