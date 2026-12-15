# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Chọn menu** | `str` (`"1"` đến `"5"`, tự `.strip()`) | Chuyển sang xử lý chức năng tương ứng | **Nhập sai menu** (ngoài `1-5`, chữ, rỗng): `Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.` |
| **1. Xem danh sách** | Không có | `<chuỗi to_text()>` và `Có <n> chương trình` | **Danh sách rỗng** (`n = 0`): `None` và `Có 0 chương trình` |
| **2. Mở một chương trình** | `str` (Tên chương trình, `.strip()`) | `Đang xem: <tên>.` (nếu vượt 5 chương trình thì thêm `Đã bỏ chương trình cũ nhất: <tên_cuối>.`) | **Tên trống hoặc dài hơn 40 ký tự**: `Tên chương trình không hợp lệ (1-40 ký tự).` **Trùng tên**: đưa node lên `head`, không tạo bản thứ hai. |
| **3. Xem tiếp** | Không có | `Đang xem tiếp: <tên_head>.` | **Danh sách rỗng** (`head is None`): `Danh sách Xem tiếp đang trống.` |
| **4. Đánh dấu đã xem xong** | `str` (Tên chương trình, `.strip()`) | `Đã xóa khỏi danh sách Xem tiếp: <tên>.` | **Không có / tên sai**: `Không tìm thấy chương trình <tên> trong danh sách Xem tiếp.` |
| **5. Thoát** | Không có | `Cảm ơn đã sử dụng FPT Play.` và kết thúc vòng lặp | Không có |

## 2. Luồng chương trình

* Khởi tạo `lst = make_list()` gồm 4 chương trình (`Cà phê sáng -> V-League vòng 5 -> Thời sự 19h -> Phim tối thứ Bảy -> None`), `head` ở đầu, `tail` ở cuối, `size = 4`, tối đa 5 chương trình.
* Vòng lặp `while True`: in menu 5 chức năng và đọc lựa chọn `choice`.
* Chọn `1`: in `to_text()` và `Có <n> chương trình`.
* Chọn `2`: đọc tên chương trình; kiểm tra độ dài `1..40` ký tự; nếu hợp lệ thì đưa lên `head`, xóa node trùng nếu có, và bỏ node cuối (`tail`) nếu vượt 5 chương trình.
* Chọn `3`: lấy tên chương trình tại `head`; nếu danh sách rỗng thì báo trống.
* Chọn `4`: đọc tên chương trình và xóa node tương ứng nếu tồn tại; cập nhật `head`, `tail` đúng các trường hợp biên.
* Chọn `5`: in lời chào và thoát vòng lặp an toàn.
* Nhập sai menu: in thông báo lỗi và quay lại menu.

## 3. Sơ đồ head, tail

* **Trước khi mở lại chương trình ở cuối (`Phim tối thứ Bảy`):**
  `head -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> [Phim tối thứ Bảy] <- tail` (`size = 4`)
* **Sau khi mở lại chương trình ở cuối (`Phim tối thứ Bảy` — Bẫy 1):**
  `head -> [Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] <- tail` (`size = 4`, `tail` lùi về `Thời sự 19h`)
* **Trước khi mở chương trình thứ 6 (`Hoạt hình cho bé` khi đã đủ 5 mục):**
  `head -> [Đố vui cuối tuần] -> [Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] <- tail` (`size = 5`)
* **Sau khi mở chương trình thứ 6 (`Hoạt hình cho bé` — Bẫy 3):**
  `head -> [Hoạt hình cho bé] -> [Đố vui cuối tuần] -> [Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] <- tail` (`size = 5`, bỏ `Thời sự 19h`)

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `add_first(value)` | Rỗng | `head = None`, `tail = None`, `size = 0` | `head = tail = [value]`, `size = 1` |
| `add_first(value)` | Một node | `head = tail = [A]`, `size = 1` | `head = [value] -> [A]`, `tail = [A]`, `size = 2` |
| `add_first(value)` | Trúng head | `head = [A] -> [B]`, `tail = [B]`, `size = 2` | `head = [value] -> [A] -> [B]`, `tail = [B]`, `size = 3` |
| `add_first(value)` | Trúng tail | `head = [A] -> [B]`, `tail = [B]`, `size = 2` | `head = [value] -> [A] -> [B]`, `tail = [B]`, `size = 3` |
| `add_first(value)` | Không có | `head = [A]`, `tail = [A]`, `size = 1` | `head = [value] -> [A]`, `tail = [A]`, `size = 2` |
| `remove(value)` | Rỗng | `head = None`, `tail = None`, `size = 0` | Trả về `None` (hoặc `False`); `head = None`, `tail = None`, `size = 0` |
| `remove(value)` | Một node | `head = tail = [A]`, xóa `"A"`, `size = 1` | Trả về `"A"` (hoặc `True`); `head = None`, `tail = None`, `size = 0` |
| `remove(value)` | Trúng head | `head = [A] -> [B]`, `tail = [B]`, xóa `"A"`, `size = 2` | Trả về `"A"` (hoặc `True`); `head = [B]`, `tail = [B]`, `size = 1` |
| `remove(value)` | Trúng tail | `head = [A] -> [B]`, `tail = [B]`, xóa `"B"`, `size = 2` | Trả về `"B"` (hoặc `True`); node trước trỏ `None`, `tail = [A]`, `size = 1` |
| `remove(value)` | Không có | `[A] -> [B]`, xóa `"X"`, `size = 2` | Trả về `None` (hoặc `False`); danh sách, `head`, `tail`, `size` giữ nguyên |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| `watch(name)` | `O(n)` | Duyệt tối đa `n` phần tử để kiểm tra trùng và tìm node trước `tail` khi vượt giới hạn 5 chương trình (`n` luôn không quá `5`). |
| `add_first(value)` | `O(1)` | Nối node mới vào đầu và cập nhật `head` (cùng `tail` nếu rỗng) không cần duyệt. |
| `remove(value)` | `O(n)` | Danh sách liên kết đơn không có con trỏ trước nên cần duyệt từ `head` để tìm node cần xóa và node liền trước. |
| `continue_watching()` | `O(1)` | Đọc trực tiếp giá trị tại `head`. |
| `to_text()` | `O(n)` | Duyệt qua toàn bộ `n` node từ `head` đến `None` để ghép chuỗi. |
| `__len__()` | `O(1)` | Trả về trực tiếp biến đếm kích thước danh sách. |