
"""Chương trình menu Co.opmart."""

from khuyen_mai import (
    make_items,
    add_item,
    update_price,
    merge_sort_items,
    cheapest
)


def show_menu():
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    items = make_items()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                rows = merge_sort_items(items)
                show_rows(rows)

            elif choice == "2":
                name = input("Tên sản phẩm: ")
                price = input("Giá (đồng): ")

                result = add_item(items, name, price)

                print("Đã thêm " + result)

            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price = input("Giá mới (đồng): ")

                real_name, old_price, new_price = update_price(
                    items, name, price
                )

                print(
                    "Đã đổi giá %s: %d -> %d"
                    % (real_name, old_price, new_price)
                )

            elif choice == "4":
                k = input("Số sản phẩm muốn xem: ")

                rows = cheapest(items, k)

                show_rows(rows)

            elif choice == "5":
                print("Tổng số sản phẩm: %d" % len(items))
                break

            else:
                print("Lỗi: Chọn chức năng từ 1 đến 5")

        except ValueError as e:
            print("Lỗi: " + str(e))


if __name__ == "__main__":
    main()
