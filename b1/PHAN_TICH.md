
# PHÂN TÍCH VÀ THIẾT KẾ: BẢNG GIÁ KHUYẾN MÃI CO.OPMART

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không cần nhập thêm | Danh sách sản phẩm được sắp xếp theo giá tăng dần, nếu cùng giá thì xếp theo tên | Không làm thay đổi danh sách gốc |
| 2. Thêm sản phẩm | Tên (str), giá (str) | Thêm sản phẩm vào cuối danh sách, in "Đã thêm <tên>" | Tên rỗng: "Tên sản phẩm không được để trống"; tên trùng: "Sản phẩm đã có: <tên>"; giá sai: "Giá phải là số nguyên từ 1000 đến 5000000" |
| 3. Đổi giá | Tên sản phẩm (str), giá mới (str) | Đổi giá và in "Đã đổi giá <tên>: <cũ> -> <mới>" | Tên rỗng: "Tên sản phẩm không được để trống"; không tìm thấy: "Không có sản phẩm <tên>"; giá sai: "Giá phải là số nguyên từ 1000 đến 5000000" |
| 4. Xem k sản phẩm rẻ nhất | k (str) | In k sản phẩm có giá thấp nhất theo thứ tự tăng dần | k nhỏ hơn 1, lớn hơn số sản phẩm, chữ hoặc rỗng: "Số sản phẩm phải từ 1 đến <n>" |
| 5. Thoát | Lựa chọn 5 | In tổng số sản phẩm hiện có và kết thúc chương trình | Không có |

### Các trường hợp dữ liệu đặc biệt

- Tên sản phẩm không phân biệt chữ hoa, chữ thường.
- Tên sản phẩm được bỏ khoảng trắng ở hai đầu trước khi xử lý.
- Giá phải là số nguyên từ 1.000 đến 5.000.000 đồng.
- Giá âm, số thập phân, chữ, chuỗi rỗng, giá nhỏ hơn 1.000 hoặc lớn hơn 5.000.000 đều không hợp lệ.
- Nếu hai sản phẩm có cùng giá thì sắp xếp theo tên sản phẩm.
- Nếu thêm sản phẩm bị lỗi thì danh sách gốc không thay đổi.
- Nếu đổi giá bị lỗi thì giá cũ được giữ nguyên.
- Khi xem bảng giá hoặc k sản phẩm rẻ nhất, danh sách gốc không bị thay đổi.

---

## 2. Luồng chương trình

### 2.1. Luồng hoạt động chính

1. Khởi tạo danh sách sản phẩm bằng hàm `make_items()`.
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn từ bàn phím.
4. Kiểm tra lựa chọn:
   - Nếu chọn 1: Gọi `merge_sort_items()` để sắp xếp danh sách và in bảng giá.
   - Nếu chọn 2: Nhập tên và giá, kiểm tra dữ liệu rồi thêm sản phẩm.
   - Nếu chọn 3: Nhập tên và giá mới, tìm sản phẩm rồi cập nhật giá.
   - Nếu chọn 4: Nhập k, kiểm tra k rồi in k sản phẩm rẻ nhất.
   - Nếu chọn 5: In tổng số sản phẩm và kết thúc chương trình.
   - Nếu nhập lựa chọn khác: In thông báo lỗi.
5. Nếu xảy ra lỗi dữ liệu, bắt `ValueError` và in thông báo bắt đầu bằng `Lỗi:`.
6. Nếu chưa chọn thoát, quay lại menu chính.

### 2.2. Mã giả

```text
BẮT ĐẦU

    items = make_items()

    LẶP VÔ HẠN:
        Hiển thị menu
        Nhập choice

        THỬ:
            NẾU choice = 1:
                rows = merge_sort_items(items)
                In rows

            NẾU choice = 2:
                Nhập name
                Nhập price
                add_item(items, name, price)

            NẾU choice = 3:
                Nhập name
                Nhập price
                update_price(items, name, price)

            NẾU choice = 4:
                Nhập k
                rows = cheapest(items, k)
                In rows

            NẾU choice = 5:
                In số lượng sản phẩm
                THOÁT VÒNG LẶP

            NGƯỢC LẠI:
                In lỗi lựa chọn

        NẾU CÓ ValueError:
            In "Lỗi: " + thông báo lỗi

KẾT THÚC
```

---

## 3. Merge Sort: Giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### 3.1. Ý tưởng giải thuật

Merge Sort là thuật toán sắp xếp theo phương pháp chia để trị.

Thuật toán chia danh sách thành các danh sách nhỏ hơn, sắp xếp từng phần rồi trộn chúng lại thành danh sách đã được sắp xếp.

### 3.2. Các bước thực hiện

**B1 - Trường hợp cơ sở:**

- Nếu danh sách có 0 hoặc 1 phần tử thì trả về một bản sao của danh sách.
- Danh sách một phần tử đã được xem là có thứ tự.

**B2 - Chia danh sách:**

- Tính vị trí giữa: `mid = len(items) // 2`.
- Chia danh sách thành hai nửa:
  - `left = items[:mid]`
  - `right = items[mid:]`

**B3 - Đệ quy:**

- Gọi `merge_sort_items(left)` để sắp xếp nửa trái.
- Gọi `merge_sort_items(right)` để sắp xếp nửa phải.
- Tiếp tục chia cho đến khi các danh sách chỉ còn 0 hoặc 1 phần tử.

**B4 - Xếp hai nửa:**

- Sau khi đệ quy kết thúc, hai danh sách trái và phải đều đã được sắp xếp tăng dần.
- So sánh từng phần tử của hai danh sách.

**B5 - Trộn:**

- So sánh giá của hai sản phẩm.
- Nếu giá bằng nhau thì so sánh tên.
- Đưa sản phẩm đứng trước vào danh sách kết quả.
- Tăng vị trí tương ứng trong danh sách trái hoặc phải.
- Khi một danh sách hết phần tử, đưa toàn bộ phần còn lại của danh sách kia vào kết quả.
- Trả về danh sách mới đã sắp xếp.

### 3.3. Lưu đồ thuật toán

```text
             BẮT ĐẦU
                 |
                 v
          Nhận danh sách items
                 |
                 v
          len(items) <= 1 ?
              /       \
            Có         Không
            |            |
            v            v
       Trả về bản    Tính mid = n // 2
          sao            |
            |        Chia left, right
            |            |
            |            v
            |     Đệ quy sắp xếp
            |       hai nửa
            |            |
            |            v
            |      Trộn hai nửa
            |            |
            |            v
            |      Trả về list mới
            |            |
            +-----+------+
                  |
                  v
              KẾT THÚC
```

### 3.4. Cây chia trên 6 sản phẩm mẫu

Danh sách ban đầu theo thứ tự ngành hàng:

| Ký hiệu | Tên sản phẩm | Giá |
|---|---|---:|
| A | Sữa tươi 1L | 32.000 |
| B | Gạo ST25 5kg | 165.000 |
| C | Nước mắm 500ml | 39.000 |
| D | Dầu ăn 1L | 52.000 |
| E | Mì gói thùng | 105.000 |
| F | Bánh quy | 39.000 |

Cây chia:

```text
                 [A B C D E F]
                  /          \
              [A B C]       [D E F]
              /    \         /    \
            [A]   [B C]    [D]   [E F]
                   / \             / \
                 [B] [C]         [E] [F]
```

### 3.5. Các lần trộn

**Lần 1: Trộn B và C**

- B: Gạo ST25 5kg - 165.000
- C: Nước mắm 500ml - 39.000

Kết quả:

```text
[C B]
```

**Lần 2: Trộn A với [C B]**

- A: Sữa tươi 1L - 32.000
- C: Nước mắm 500ml - 39.000
- B: Gạo ST25 5kg - 165.000

Kết quả:

```text
[A C B]
```

**Lần 3: Trộn E và F**

- E: Mì gói thùng - 105.000
- F: Bánh quy - 39.000

Kết quả:

```text
[F E]
```

**Lần 4: Trộn D với [F E]**

- F: Bánh quy - 39.000
- D: Dầu ăn 1L - 52.000
- E: Mì gói thùng - 105.000

Kết quả:

```text
[F D E]
```

**Lần 5: Trộn [A C B] với [F D E]**

So sánh lần lượt:

- A (32.000) đứng trước F (39.000).
- C (39.000) và F (39.000): so sánh tên, Bánh quy đứng trước Nước mắm.
- C (39.000) đứng trước D (52.000).
- B (165.000) đứng sau E (105.000).

Kết quả cuối cùng:

```text
1. Sữa tươi 1L - 32000 đ
2. Bánh quy - 39000 đ
3. Nước mắm 500ml - 39000 đ
4. Dầu ăn 1L - 52000 đ
5. Mì gói thùng - 105000 đ
6. Gạo ST25 5kg - 165000 đ
```

---

## 4. Ba câu hỏi kiểm tra đệ quy

### Câu 1: Điều kiện dừng của hàm đệ quy là gì?

Điều kiện dừng là:

```python
if len(items) <= 1:
    return items[:]
```

Khi danh sách có 0 hoặc 1 phần tử, hàm không tiếp tục gọi đệ quy mà trả về một danh sách mới.

Điều kiện này giúp thuật toán kết thúc và tránh gọi đệ quy vô hạn.

### Câu 2: Mỗi lần gọi đệ quy thì bài toán nhỏ đi như thế nào?

Mỗi lần gọi hàm, danh sách được chia thành hai nửa:

```python
mid = len(items) // 2

left = merge_sort_items(items[:mid])
right = merge_sort_items(items[mid:])
```

Kích thước mỗi danh sách con giảm khoảng một nửa so với danh sách ban đầu.

Quá trình tiếp tục cho đến khi mỗi danh sách chỉ còn tối đa một phần tử.

### Câu 3: Điều gì xảy ra nếu điều kiện cơ sở viết `len(items) == 1`?

Nếu viết:

```python
if len(items) == 1:
    return items[:]
```

thì khi danh sách rỗng có độ dài bằng 0, điều kiện không được thỏa mãn.

Hàm tiếp tục chia danh sách rỗng thành hai danh sách rỗng rồi gọi lại chính nó vô hạn.

Kết quả có thể gây lỗi `RecursionError` do vượt quá giới hạn đệ quy.

Vì vậy nên viết:

```python
if len(items) <= 1:
    return items[:]
```

---

## 5. Big-O và so sánh với Selection Sort

### 5.1. Độ phức tạp thời gian của Merge Sort

Merge Sort chia danh sách thành hai nửa ở mỗi cấp đệ quy.

Ở mỗi cấp, quá trình trộn cần duyệt qua tổng cộng n phần tử, nên mất O(n) thời gian.

Số cấp chia là khoảng log2(n).

Do đó:

```text
T(n) = 2T(n/2) + O(n)

=> T(n) = O(n log n)
```

Các trường hợp:

| Trường hợp | Độ phức tạp |
|---|---|
| Tốt nhất | O(n log n) |
| Trung bình | O(n log n) |
| Xấu nhất | O(n log n) |

### 5.2. Bộ nhớ phụ

Merge Sort tạo các danh sách con và danh sách kết quả mới trong quá trình trộn.

- Bộ nhớ phụ cho các danh sách: O(n).
- Ngăn xếp đệ quy: O(log n).
- Tổng bộ nhớ phụ: O(n).

Thuật toán không sửa danh sách ban đầu mà trả về một danh sách mới đã sắp xếp.

### 5.3. So sánh Merge Sort và Selection Sort

| Tiêu chí | Merge Sort | Selection Sort |
|---|---|---|
| Phương pháp | Chia để trị | Chọn phần tử nhỏ nhất |
| Thời gian tốt nhất | O(n log n) | O(n²) |
| Thời gian trung bình | O(n log n) | O(n²) |
| Thời gian xấu nhất | O(n log n) | O(n²) |
| Bộ nhớ phụ | O(n) | O(1) |
| Đệ quy | Có | Không bắt buộc |
| Hiệu quả với dữ liệu lớn | Tốt | Kém |

### 5.4. Vì sao Merge Sort nhanh hơn Selection Sort với 50.000 sản phẩm?

Với 50.000 sản phẩm:

**Merge Sort:**

Số phép xử lý có mức độ tương đương:

```text
50.000 × log2(50.000)
≈ 780.482
```

**Selection Sort:**

Số phép so sánh:

```text
50.000 × 49.999 / 2
= 1.249.975.000
```

Selection Sort phải thực hiện gần 1,25 tỷ phép so sánh, trong khi Merge Sort chỉ cần mức độ vài trăm nghìn phép xử lý ở mỗi cấp chia và trộn.

Vì vậy Merge Sort phù hợp hơn nhiều với yêu cầu sắp xếp 50.000 sản phẩm trong thời gian 3 giây.

### 5.5. Kết luận

- Merge Sort có độ phức tạp O(n log n), phù hợp với danh sách lớn.
- Selection Sort có độ phức tạp O(n²), không phù hợp với 50.000 sản phẩm.
- Merge Sort sử dụng thêm bộ nhớ O(n) nhưng đổi lại tốc độ sắp xếp tốt hơn.
- Hàm `merge_sort_items()` sử dụng đệ quy, không dùng `sort()` hoặc `sorted()`.
- Danh sách gốc được giữ nguyên sau khi sắp xếp.
- Khi hai sản phẩm có cùng giá, thuật toán tiếp tục so sánh tên để đảm bảo đúng thứ tự yêu cầu.
