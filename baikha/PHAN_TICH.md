# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1 (2 cách xem)** (`view_menu`, `running_balances`) | - `sub_choice` (`str`): `"1"` (toàn bộ kèm số dư) hoặc `"2"` (`k` giao dịch gần nhất).<br>- Nếu chọn `"2"`: nhập thêm `k` (`int`, `k >= 1`). | - Cách 1: in từng dòng `<mã> \| <loại> \| <tiền> \| số dư <số dư sau dòng đó>` tính trong 1 lượt duyệt.<br>- Cách 2: in tối đa `k` giao dịch cuối sổ theo thứ tự mới nhất trước `<mã> \| <loại> \| <tiền>`. | - Cách 2 với `k > len(book)`: in toàn bộ giao dịch hiện có theo chiều mới nhất trước.<br>- Cách 2 với `k <= 0` hoặc không phải số nguyên (`"0"`, `"-2"`, `"abc"`): in `Lỗi: Số giao dịch phải là số nguyên dương`.<br>- Chọn ngoài `"1"`, `"2"`: in `Lựa chọn không hợp lệ.`. |
| **2** (`add_menu`, `add_tx`, `next_code`) | - `kind_text` (`str`): `"THU"` hoặc `"CHI"` (không phân biệt hoa thường, cho phép dư khoảng trắng đầu cuối).<br>- `amount_text` (`str`): số tiền nguyên dương. | Tự sinh mã kế tiếp (`GD007`, ...), thêm giao dịch vào cuối sổ và in:<br>`Đã ghi <mã>. Số dư: <số dư mới>` | - Chi đúng bằng số dư hiện tại: hợp lệ, ghi giao dịch và số dư về `0đ`.<br>- Chi vượt quá số dư hiện tại: giữ nguyên sổ, in `Lỗi: Không đủ tiền trong quỹ: số dư <tiền>`.<br>- Loại khác `THU`/`CHI` (`"rut"`): giữ nguyên sổ, in `Lỗi: Loại giao dịch phải là THU hoặc CHI`.<br>- Số tiền `<= 0`, số thực hoặc chữ (`"0"`, `"-5"`, `"1.5"`): giữ nguyên sổ, in `Lỗi: Số tiền phải là số nguyên dương`. |
| **3 (2 báo cáo)** (`report_menu`, `totals`, `top_expenses`) | `sub_choice` (`str`): `"1"` (tổng hợp thu chi) hoặc `"2"` (top 3 khoản chi lớn nhất). | - Báo cáo 1: in `Tổng thu: <thu> \| Tổng chi: <chi> \| Số dư: <dư>`.<br>- Báo cáo 2: in tối đa 3 khoản `CHI` lớn nhất dạng `<hạng>. <mã> \| CHI \| <tiền>`, không làm đổi sổ gốc. | - Hai khoản chi bằng tiền nhau: giữ đúng thứ tự xuất hiện ban đầu trong sổ.<br>- Sổ chưa có khoản `CHI` nào: in `Chưa có khoản chi nào.`.<br>- Chọn ngoài `"1"`, `"2"`: in `Lựa chọn không hợp lệ.`. |
| **4** (`benchmark_menu`, `benchmark`) | Không nhập từ bàn phím; đo tự động trên `make_big_book(n)` với `n = 20.000, 40.000, 80.000` (`number = 10`). | Bảng `n \| tính số dư (ms) \| getsizeof list sổ (byte)` kèm tỉ lệ gấp lên `(x...)` của thời gian. | Tạo sổ giả lập riêng, không ảnh hưởng tới sổ quỹ đang trực ca. |
| **Menu chính, menu phụ** (`main`) | `choice` (`str`): lựa chọn `"1".."5"` ở menu chính; `"1".."2"` ở các menu phụ. | Chọn `"5"` ở menu chính: in `Chốt ca với số dư <tiền>. Tạm biệt!` và kết thúc chương trình. | - Menu chính nhập sai (`"0"`, `"9"`, chữ): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.<br>- Menu phụ nhập sai: in `Lựa chọn không hợp lệ.`. |

## 2. Luồng chương trình

```text
BẮT ĐẦU:
    book <- make_book()
    LẶP VÔ HẠN:
        In menu chính (1..5)
        Đọc choice từ bàn phím (cắt khoảng trắng hai đầu)
        NẾU choice == "1":
            Đọc cách xem ("1" hoặc "2")
            - "1": balances <- running_balances(book) -> in từng giao dịch ghép với số dư tương ứng
            - "2": đọc k -> kiểm tra nguyên dương -> duyệt ngược book[-k:] in từ mới nhất về cũ hơn
            - Khác: in "Lựa chọn không hợp lệ."
        NẾU choice == "2":
            Đọc kind_text, amount_text
            THỬ gọi add_tx(book, kind_text, amount_text) -> in mã vừa ghi và balance(book)
            BẮT ValueError -> in "Lỗi: <thông báo>"
        NẾU choice == "3":
            Đọc loại báo cáo ("1" hoặc "2")
            - "1": gọi totals(book) -> in Tổng thu | Tổng chi | Số dư
            - "2": gọi top_expenses(book, 3) -> nếu rỗng in "Chưa có khoản chi nào.", ngược lại in top 1..3
            - Khác: in "Lựa chọn không hợp lệ."
        NẾU choice == "4":
            Gọi benchmark((20000, 40000, 80000)) -> in bảng thời gian và getsizeof
        NẾU choice == "5":
            In "Chốt ca với số dư <balance(book)>. Tạm biệt!" -> THOÁT VÒNG LẶP
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| **Cộng lại từ đầu cho mỗi dòng** | Dòng 1 tốn `1` phép tính, dòng 2 tốn `2` phép tính, ..., dòng `n` tốn `n` phép tính. Tổng cộng: `1 + 2 + ... + n = n(n + 1) / 2` phép cộng/trừ. | `O(n^2)` | Khoảng `40.000 * 40.001 / 2 ≈ 800.020.000` phép tính (~800 triệu bước, gấp `20.000` lần một lượt duyệt 40.000 dòng). Dựa trên tốc độ thực tế `~1.6 ms` cho 40.000 bước, cách này sẽ mất khoảng **`~32 giây`**, làm treo giao diện. |
| **Một lượt duyệt** (`running_balances`) | Nhớ số dư tích lũy `current` ngay sau dòng trước để tính dòng kế tiếp, mỗi giao dịch chỉ cộng/trừ đúng `1` lần. Tổng cộng: đúng **`n`** phép cộng/trừ. | `O(n)` | Chỉ tốn đúng `40.000` phép tính, chạy xong thực tế trong khoảng **`~2 – 3 ms`** (nhanh hơn giới hạn 1 giây hàng trăm lần). |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.12.14 (64-bit) trên Windows 10/11 x64.

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 0.71 | 173016 |
| 40.000 | 1.59 (x2.2) | 351064 |
| 80.000 | 3.54 (x2.2) | 711960 |

**Nhận xét:**

1. **Khi `n` gấp đôi thì thời gian và `getsizeof` tăng bao nhiêu lần?**
   - Thời gian chạy `balance(book)` tăng xấp xỉ **`~2 lần`** (`x2.2` từ `20.000 -> 40.000` và `x2.2` từ `40.000 -> 80.000`), phản ánh đúng độ phức tạp tuyến tính `O(n)`.
   - Dung lượng `sys.getsizeof(book)` cũng tăng xấp xỉ **`~2 lần`** (`351064 / 173016 ≈ 2.03` lần và `711960 / 351064 ≈ 2.03` lần), vì mảng con trỏ bên trong đối tượng `list` mở rộng tuyến tính theo `n` (`O(n)`).

2. **`sys.getsizeof` của `list` sổ có tính các `list` con không?**
   - **Không.** `sys.getsizeof(book)` chỉ đo dung lượng *nông (shallow)* của riêng đối tượng `list` ngoài cùng: gồm phần header quản lý của `list` cộng với mảng chứa các con trỏ tham chiếu (mỗi con trỏ 8 byte trên hệ 64-bit, nên `20.000` phần tử tối thiểu `160.000 byte` cộng phần cấp phát dự phòng over-allocation ra `173.016 byte`). Nó **không cộng** bộ nhớ của `n` danh sách con `[mã, loại, số tiền]` hay bộ nhớ của các chuỗi `"GD..."`, `"THU"`/`"CHI"` và các số nguyên `int` nằm bên trong từng giao dịch.
