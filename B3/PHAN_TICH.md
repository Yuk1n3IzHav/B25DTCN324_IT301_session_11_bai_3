# PHÂN TÍCH — SAPO PRINT TEMPLATE CLI

## 1. Input / Output của từng chức năng

### Chức năng 1 — Xem các mẫu in
- **Input:** Danh sách mẫu hiện có, khởi tạo bởi `make_templates()`.
- **Output:** In từng mẫu theo thứ tự, đánh số từ 1.
- **Trường hợp thường:** Hiển thị đủ ba mẫu mặc định.
- **Bẫy:** Sau khi thêm mẫu hợp lệ, danh sách có thêm mẫu mới; mẫu không hợp lệ không được thêm nên danh sách không đổi.

### Chức năng 2 — Thêm mẫu in
- **Input:** Chuỗi người dùng nhập.
- **Xử lý:** `clean()` bỏ khoảng trắng hai đầu và kiểm tra độ dài từ 1 đến 200; `check_template()` kiểm tra ngoặc và nháy kép.
- **Output:** Thành công thì thêm vào danh sách và báo `Đã thêm mẫu n.`; thất bại báo `Lỗi: ...`.
- **Trường hợp thường:** `Mã: {ma_don} (ngày [ngay_dat])` được làm sạch và thêm vào danh sách.
- **Bẫy:** Chuỗi rỗng/chỉ có khoảng trắng hoặc dài 201 ký tự báo `Mẫu in phải có từ 1 đến 200 ký tự`; `Hạn: {han` báo lỗi ngoặc mở ở vị trí 6. Mẫu lỗi không được thêm.

### Chức năng 3 — Kiểm tra một mẫu
- **Input:** Chế độ kiểm tra (1 hoặc 2) và chuỗi mẫu.
- **Output:** Chế độ 1 chỉ in `Hợp lệ` hoặc `Không hợp lệ`; chế độ 2 in `Hợp lệ` hoặc thông báo lỗi đầu tiên kèm vị trí.
- **Trường hợp thường:** Các cặp ngoặc đúng thứ tự và ngoặc nằm trong nháy kép đều hợp lệ.
- **Bẫy:** `([)]` lỗi tại ký tự `)` ở vị trí 3; nháy kép chưa đóng báo vị trí dấu nháy mở; ngoặc mở còn lại báo ngoặc mở gần cuối nhất. Nhập sai menu phụ báo `Lựa chọn không hợp lệ.` rồi hỏi lại.

### Chức năng 4 — Thoát
- **Input:** Lựa chọn `4`.
- **Output:** In `Đã lưu các mẫu in. Tạm biệt!` và kết thúc vòng lặp.
- **Bẫy:** Lựa chọn menu chính không phải 1–4 (kể cả chữ hoặc để trống) báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi hiển thị lại menu.

## 2. Luồng chương trình (mã giả)

1. Tạo danh sách bằng `make_templates()`.
2. Lặp hiển thị menu và đọc lựa chọn:
   - `1`: duyệt danh sách, in mẫu kèm số thứ tự.
   - `2`: đọc mẫu; gọi `add_template`; bắt `ValueError` để in lỗi và tiếp tục.
   - `3`: hỏi chế độ đến khi nhận `1` hoặc `2`; đọc mẫu và gọi `check_template`. Chế độ 1 chỉ in đúng/sai; chế độ 2 in `Hợp lệ` hoặc lỗi chi tiết.
   - `4`: in lời chào tạm biệt và thoát.
   - Khác: báo lựa chọn không hợp lệ rồi quay lại menu.

## 3. Chạy tay thuật toán LinkedStack

Quy ước ngăn xếp dưới đây biểu diễn **đáy → đỉnh**. Mỗi phần tử lưu ký tự ngoặc mở và vị trí.

### Mẫu `Giảm (10%]`

| Ký tự | Xử lý | Ngăn xếp sau ký tự |
|---|---|---|
| `G`, `i`, `ả`, `m`, khoảng trắng | Không phải ngoặc | Rỗng |
| `(` ở vị trí 6 | Push `('(', 6)` | `('(', 6)` |
| `1`, `0`, `%` | Không phải ngoặc | `('(', 6)` |
| `]` ở vị trí 10 | Đỉnh là `(` ở vị trí 6, không khớp `]`; báo lỗi | `('(', 6)` |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

### Mẫu `([)]`

| Ký tự | Xử lý | Ngăn xếp sau ký tự |
|---|---|---|
| `(` ở vị trí 1 | Push `('(', 1)` | `('(', 1)` |
| `[` ở vị trí 2 | Push `('[', 2)` | `('(', 1)`, `('[', 2)` |
| `)` ở vị trí 3 | Cần `(` nhưng đỉnh là `[`; báo lỗi ngay | `('(', 1)`, `('[', 2)` |

Kết quả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`. Không đọc tiếp `]` vì đã gặp lỗi đầu tiên.

## 4. Vì sao chỉ đếm số ngoặc là không đủ?

Đếm tổng số ngoặc mở và đóng chỉ biết số lượng có cân bằng hay không, không biết thứ tự lồng nhau và loại ngoặc tương ứng. Ví dụ `([)]` có hai ngoặc mở và hai ngoặc đóng nhưng sai thứ tự. Ngăn xếp lưu ngoặc mở gần nhất, nên mỗi ngoặc đóng phải khớp đúng với phần tử ở đỉnh.

## 5. Độ phức tạp và bộ nhớ

Gọi `n` là số ký tự của mẫu:
- **Thời gian:** `O(n)` — duyệt chuỗi một lần; mỗi ngoặc được push/pop tối đa một lần, các thao tác LinkedStack đều `O(1)`.
- **Bộ nhớ phụ:** `O(n)` trong trường hợp xấu nhất.
- **Ngăn xếp lớn nhất khi nào:** Khi mẫu có nhiều ngoặc mở liên tiếp mà chưa có ngoặc đóng, ví dụ `((((...` hoặc `{[(`. Tối đa lưu số ngoặc mở chưa được đóng, không vượt quá `n` phần tử.
