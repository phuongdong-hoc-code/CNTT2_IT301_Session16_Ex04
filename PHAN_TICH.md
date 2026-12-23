# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Menu `1` | Các dòng `STT. <mã> | <nhóm> | ghế <ghế>` | `Không còn khách chờ` (nếu rỗng); không sửa danh sách gốc |
| 2. Check-in hành khách | `ticket`, `group`, `seat` (`str`) | `Đã check-in <mã>` | `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`; `Lỗi: Hành khách đã check-in: <mã>`; `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`; `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`; `Lỗi: Ghế <ghế> đã có người` |
| 3. Mời khách lên máy bay | `k_text` (`str`) | `Mời lên máy bay: <mã>, <mã>` | `Lỗi: Số khách phải từ 1 đến <n>` |
| 4. Thoát | Menu `4` | `Còn <n> khách chờ. Tạm biệt!` | Lựa chọn sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `passengers = make_passengers()`.
2. Vào vòng lặp `while True`: in menu chính (từ lượt 2 trở đi), đọc lựa chọn `1-4`.
3. `1`: gọi `boarding_order(passengers)` và in danh sách hoặc `Không còn khách chờ`.
4. `2`: nhập mã vé, nhóm, ghế -> gọi `check_in(...)`; bắt `ValueError` in `Lỗi: <msg>`.
5. `3`: nhập `k` -> gọi `board(...)`; bắt `ValueError` in `Lỗi: <msg>`.
6. `4`: in số khách chờ còn lại và thoát.
7. Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa so sánh ba tiêu chí

Để xếp theo:
1. Nhóm ưu tiên tăng dần (`0 < 1 < 2`),
2. Hàng ghế **giảm dần** (hàng lớn lên trước),
3. Chữ ghế **tăng dần** (`A < B < ... < F`),

ta dùng tuple khóa `(group_rank(group), -row, letter)`. Dấu trừ `-row` đảo chiều so sánh số hàng trong Python mà vẫn giữ nguyên phép so sánh `>`/`<` chuẩn của Insertion sort trên tuple.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

- **Giải thuật từng bước:**
  - B1: Chép từng phần tử `copied = [[p[0], p[1], p[2]] for p in passengers]`.
  - B2: Với `i` từ `1` đến `len(copied) - 1`, lưu `current = copied[i]`.
  - B3: Dịch các phần tử ở `0..i-1` có khóa lớn hơn khóa của `current` sang phải 1 ô.
  - B4: Đặt `current` vào vị trí `j + 1`.
- **Lưu đồ (mô tả):** `[Bắt đầu]` -> `[Chép danh sách]` -> `[i < n?]` --(Đúng)--> `[Dịch phần tử khóa lớn hơn sang phải]` -> `[Chèn current]` -> `[i + 1]` --(Sai)--> `[Trả về copied]`.
- **Chạy tay trên 6 khách mẫu** (kết quả cuối cùng):
  1. `VJ1004 | Hỗ trợ đặc biệt | ghế 18B`
  2. `VJ1002 | SkyBoss | ghế 2A`
  3. `VJ1006 | SkyBoss | ghế 1C`
  4. `VJ1005 | Thường | ghế 31A`
  5. `VJ1003 | Thường | ghế 31F`
  6. `VJ1001 | Thường | ghế 12C`