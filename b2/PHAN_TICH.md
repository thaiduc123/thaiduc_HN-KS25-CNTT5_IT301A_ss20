
# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch theo tiêu chí | Tiêu chí (str: 1, 2, 3) | Danh sách suất chiếu đã sắp xếp | Tiêu chí phải là 1, 2 hoặc 3 |
| Đặt vé | Mã suất (str), số vé (str) | Đã đặt vé suất Sxx, còn n ghế | Không có suất Sxx; Suất Sxx đã hết vé; Số vé phải từ 1 đến n |
| Xem suất còn vé | Không cần nhập | Danh sách suất còn ghế, sắp xếp theo giờ | Không có suất nào còn vé thì danh sách rỗng |
| Thoát | Lựa chọn 4 | Kết thúc chương trình | Không có |

## 2. Luồng chương trình

1. Tạo danh sách 6 suất chiếu bằng `make_shows()`.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng:
   - Chọn 1: Nhập tiêu chí, kiểm tra và sắp xếp lịch chiếu.
   - Chọn 2: Nhập mã suất và số vé, kiểm tra rồi cập nhật ghế trống.
   - Chọn 3: Lọc các suất còn vé và sắp xếp theo giờ.
   - Chọn 4: Thoát chương trình.
4. Nếu dữ liệu không hợp lệ, in thông báo lỗi và quay lại menu.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Các khóa tuple:

- Tiêu chí 1: `(giờ, phòng)` – giờ tăng dần, nếu trùng giờ thì phòng tăng dần.
- Tiêu chí 2: `(-ghế trống, giờ, phòng)` – ghế trống giảm dần, nếu bằng nhau thì giờ tăng dần, sau đó phòng tăng dần.
- Tiêu chí 3: `(tên phim, giờ)` – tên phim A-Z, nếu trùng phim thì giờ tăng dần.

Python so sánh tuple lần lượt từ trái sang phải. Khi phần tử ở vị trí hiện tại bằng nhau, Python xét phần tử tiếp theo.

### Chạy tay tiêu chí 2

| Mã suất | Ghế trống | Khóa tuple |
|---|---:|---|
| S01 | 42 | `(-42, "19:30", 3)` |
| S02 | 120 | `(-120, "09:15", 1)` |
| S03 | 42 | `(-42, "09:15", 2)` |
| S04 | 0 | `(0, "21:50", 1)` |
| S05 | 80 | `(-80, "14:00", 2)` |
| S06 | 42 | `(-42, "19:30", 1)` |

Sắp xếp tăng dần theo khóa tuple:

1. S02 – 120 ghế
2. S05 – 80 ghế
3. S03 – 42 ghế, 09:15, phòng 2
4. S06 – 42 ghế, 19:30, phòng 1
5. S01 – 42 ghế, 19:30, phòng 3
6. S04 – 0 ghế

Kết quả: `S02, S05, S03, S06, S01, S04`.

## 4. Vì sao reverse=True sai

Nếu dùng khóa `(ghế trống, giờ, phòng)` và `reverse=True`, Python sẽ đảo ngược toàn bộ thứ tự so sánh của tuple.

Với ba suất cùng 42 ghế:
- S01: `("42", "19:30", 3)`
- S03: `("42", "09:15", 2)`
- S06: `("42", "19:30", 1)`

Kết quả sai sẽ là: `S01, S06, S03`.

Trong khi yêu cầu đúng là: `S03, S06, S01`.

Lý do: `reverse=True` khiến cả giờ và phòng cũng giảm dần. Cách đúng là dùng khóa `(-ghế trống, giờ, phòng)` và không dùng `reverse=True`.

## 5. Big-O, sorted và list.sort()

- `sort_shows()` sử dụng `sorted()` nên độ phức tạp thời gian trung bình và trường hợp xấu là O(n log n).
- Việc tạo khóa cho từng suất chiếu cần O(n), không làm thay đổi độ phức tạp tổng thể.
- `sorted()` trả về một list mới, không thay đổi danh sách ban đầu.
- `list.sort()` sắp xếp trực tiếp trên list ban đầu và trả về `None`.

Bài này sử dụng `sorted()` để giữ nguyên thứ tự danh sách suất chiếu gốc.
