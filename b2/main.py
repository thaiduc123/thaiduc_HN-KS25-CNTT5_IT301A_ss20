
"""Chương trình menu lịch suất chiếu CGV."""

from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """In danh sách suất chiếu."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print(
            "%d. %s | %s | P%d | %s | %d ghế"
            % (k, code, time, room, film, seats)
        )


def main():
    """Vòng lặp menu chính."""

    shows = make_shows()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            # Chức năng 1: Xem lịch theo tiêu chí.
            if choice == "1":
                print("1. Theo giờ chiếu")
                print("2. Nhiều ghế trống nhất")
                print("3. Theo tên phim")

                criterion = input("Chọn tiêu chí (1-3): ")

                rows = sort_shows(shows, criterion)

                show_rows(rows)

            # Chức năng 2: Đặt vé.
            elif choice == "2":
                code = input("Mã suất: ")
                seats = input("Số vé: ")

                real_code, remaining = book(shows, code, seats)

                print(
                    "Đã đặt vé suất %s, còn %d ghế"
                    % (real_code, remaining)
                )

            # Chức năng 3: Xem suất còn vé.
            elif choice == "3":
                rows = still_open(shows)

                show_rows(rows)

            # Chức năng 4: Thoát.
            elif choice == "4":
                break

            else:
                print("Lỗi: Chọn chức năng từ 1 đến 4")

        except ValueError as e:
            print("Lỗi: " + str(e))


if __name__ == "__main__":
    main()
