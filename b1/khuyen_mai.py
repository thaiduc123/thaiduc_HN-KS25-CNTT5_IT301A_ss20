
"""Bảng giá khuyến mãi Co.opmart."""


def make_items():
    """Dữ liệu mẫu."""
    return [
        ("Sữa tươi 1L", 32000),
        ("Gạo ST25 5kg", 165000),
        ("Nước mắm 500ml", 39000),
        ("Dầu ăn 1L", 52000),
        ("Mì gói thùng", 105000),
        ("Bánh quy", 39000)
    ]


def check_price(text):
    """Kiểm tra giá sản phẩm."""
    try:
        price = int(text)
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")

    if str(text).strip() == "":
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")

    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")

    return price


def find_index(items, name):
    """Tìm sản phẩm theo tên."""
    name = name.strip().lower()

    for i in range(len(items)):
        if items[i][0].strip().lower() == name:
            return i

    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm."""
    name = name.strip()

    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    if find_index(items, name) != -1:
        raise ValueError("Sản phẩm đã có: " + name)

    price = check_price(price_text)

    items.append((name, price))

    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm."""
    name = name.strip()

    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    index = find_index(items, name)

    if index == -1:
        raise ValueError("Không có sản phẩm " + name)

    price = check_price(price_text)

    old_price = items[index][1]
    real_name = items[index][0]

    items[index] = (real_name, price)

    return real_name, old_price, price


def comes_first(x, y):
    """So sánh hai sản phẩm."""
    if x[1] < y[1]:
        return True

    if x[1] > y[1]:
        return False

    return x[0].lower() <= y[0].lower()


def merge_sort_items(items):
    """Merge Sort đệ quy, không sửa danh sách gốc."""

    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2

    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def cheapest(items, k_text):
    """Lấy k sản phẩm rẻ nhất."""

    try:
        k = int(k_text)
    except (ValueError, TypeError):
        raise ValueError(
            "Số sản phẩm phải từ 1 đến " + str(len(items))
        )

    if str(k_text).strip() == "":
        raise ValueError(
            "Số sản phẩm phải từ 1 đến " + str(len(items))
        )

    if k < 1 or k > len(items):
        raise ValueError(
            "Số sản phẩm phải từ 1 đến " + str(len(items))
        )

    rows = merge_sort_items(items)

    return rows[:k]
