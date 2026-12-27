
"""Quản lý lịch suất chiếu CGV."""


def make_shows():
    """Dữ liệu mẫu theo thứ tự lên lịch."""
    return [
        ["S01", "Lật Mặt 8", "19:30", 3, 42],
        ["S02", "Doraemon", "09:15", 1, 120],
        ["S03", "Lật Mặt 8", "09:15", 2, 42],
        ["S04", "Mai", "21:50", 1, 0],
        ["S05", "Doraemon", "14:00", 2, 80],
        ["S06", "Mai", "19:30", 1, 42]
    ]


def check_criterion(text):
    """Kiểm tra tiêu chí sắp xếp."""
    criterion = text.strip()

    if criterion not in ("1", "2", "3"):
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

    return criterion


def sort_shows(shows, criterion):
    """Sắp xếp suất chiếu bằng sorted và khóa tuple."""

    criterion = check_criterion(criterion)

    # Tiêu chí 1: Giờ tăng, cùng giờ thì phòng tăng.
    if criterion == "1":
        rows = sorted(
            shows,
            key=lambda show: (show[2], show[3])
        )

    # Tiêu chí 2: Ghế giảm, cùng ghế thì giờ tăng, phòng tăng.
    elif criterion == "2":
        rows = sorted(
            shows,
            key=lambda show: (-show[4], show[2], show[3])
        )

    # Tiêu chí 3: Tên phim A-Z, cùng phim thì giờ tăng.
    else:
        rows = sorted(
            shows,
            key=lambda show: (show[1].lower(), show[2])
        )

    return rows


def find_show(shows, code):
    """Tìm suất chiếu theo mã, không phân biệt hoa thường."""

    code = code.strip().lower()

    for show in shows:
        if show[0].lower() == code:
            return show

    raise ValueError("Không có suất " + code.upper())


def book(shows, code, seats_text):
    """Đặt vé và cập nhật số ghế trống."""

    show = find_show(shows, code)

    # Kiểm tra suất đã hết vé.
    if show[4] == 0:
        raise ValueError("Suất " + show[0] + " đã hết vé")

    # Kiểm tra số vé nhập vào.
    try:
        seats = int(seats_text)
    except (ValueError, TypeError):
        raise ValueError(
            "Số vé phải từ 1 đến " + str(show[4])
        )

    if str(seats_text).strip() == "":
        raise ValueError(
            "Số vé phải từ 1 đến " + str(show[4])
        )

    if seats < 1 or seats > show[4]:
        raise ValueError(
            "Số vé phải từ 1 đến " + str(show[4])
        )

    # Cập nhật số ghế còn lại.
    show[4] = show[4] - seats

    return show[0], show[4]


def still_open(shows):
    """Lấy các suất còn vé và sắp xếp theo giờ."""

    rows = []

    for show in shows:
        if show[4] > 0:
            rows.append(show)

    return sort_shows(rows, "1")
