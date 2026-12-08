# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ | không có | Sơ đồ các hàng + dòng màn hình, rồi `Còn trống <a>/<n> ghế` (ví dụ phòng mẫu: `Còn trống 44/50 ghế`) | Không có bẫy dữ liệu |
| 2. Đặt ghế | tên ghế (str), ví dụ `C5` hoặc `c5` | `Đã đặt ghế C5.` | `5B`, `CC5`, `C`, `C-1`, rỗng: `Lỗi: Ghế không hợp lệ`; `F1`, `A11`, `A0`: `Lỗi: Ghế ngoài phòng chiếu`; ghế đã đặt: `Lỗi: Ghế C5 đã có người đặt` |
| 3. Hủy ghế | tên ghế (str) | `Đã hủy ghế C5.` | Hai lỗi tên ghế như trên; ghế đang trống: `Lỗi: Ghế C5 chưa được đặt` |
| 4. Tìm ghế ngồi cùng nhau | số người k (nhập chuỗi, đổi sang int) | `Gợi ý: A5 đến A7` (khối đầu tiên, hàng A trước, trái sang phải) | k không phải số nguyên hoặc ngoài 1–10: `Lỗi: Số người phải là số nguyên từ 1 đến 10`; không có khối: `Không còn đủ ghế liền nhau.`; k = 10 ra khối cả hàng (`B1 đến B10`); khối ở cuối hàng vẫn được tìm thấy |
| 5. Thoát | không có | `Chúc quý khách xem phim vui vẻ!` rồi dừng vòng lặp | Không có |
| Menu | lựa chọn (str) | chạy chức năng tương ứng | ngoài 1–5 hoặc không phải số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mọi lỗi nghiệp vụ chỉ in ra rồi quay lại menu, chương trình không dừng.

## 2. Luồng chương trình

```
hall = make_sample_hall()
lặp mãi:
    in menu; đọc lựa chọn (bỏ khoảng trắng hai đầu)
    nếu "1": in render(hall) và "Còn trống a/n ghế" (a, n từ free_count)
    nếu "2" hoặc "3":
        đọc tên ghế
        thử book / cancel; thành công thì in "Đã đặt/Đã hủy ghế <tên chuẩn>."
        gặp ValueError thì in "Lỗi: <thông báo>"
    nếu "4":
        đọc k; không đổi được sang int hoặc ngoài 1..10 thì in lỗi, quay lại menu
        block = find_block(hall, k)
        in "Gợi ý: <đầu> đến <cuối>" hoặc "Không còn đủ ghế liền nhau."
    nếu "5": in lời chào, thoát vòng lặp
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

find_block(hall, k):
    với mỗi hàng r:
        run = 0
        với mỗi cột c:
            nếu ô trống thì run += 1, ngược lại run = 0
            nếu run == k thì trả về (hàng r cột c-k+1, hàng r cột c)
    trả về None
```

Các hàm nghiệp vụ (`make_hall`, `parse_seat`, `book`, `cancel`, `free_count`, `find_block`) không gọi `input()` hay `print()`; chỉ `main.py` đọc và in.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

`a = [["."] * 3] * 2`: toán tử `*` chỉ nhân bản **tham chiếu**, nên hai phần tử của `a` cùng trỏ đến một list.

```
a ──> [ ref0, ref1 ]
         │     │
         └──┬──┘
            ▼
        [".", ".", "."]      (chỉ một list hàng duy nhất)
```

Cách dùng trong `make_hall`: `b = [["."] * 3 for _ in range(2)]`; biểu thức `["."] * 3` được tính lại ở mỗi vòng lặp nên tạo list mới.

```
b ──> [ ref0, ref1 ]
         │     │
         ▼     ▼
   [".",".","."]  [".",".","."]   (hai list hàng riêng)
```

Kiểm chứng:

```
a[0] is a[1]  -> True    (cùng một list)
b[0] is b[1]  -> False   (hai list riêng)
a[0][0] = "X" -> a = [["X",".","."], ["X",".","."]]   (hàng khác đổi theo: lỗi A3 -> B3, C3...)
b[0][0] = "X" -> b = [["X",".","."], [".",".","."]]   (chỉ hàng A đổi)
```

Chuỗi `"."` là bất biến nên `["."] * 3` an toàn trong một hàng; lỗi chỉ xảy ra khi nhân bản chính list hàng (đối tượng khả biến).

## 4. Công thức chỉ số và Big-O

Đổi tên ghế (ví dụ `C5`) thành chỉ số: bỏ khoảng trắng, đổi thành chữ hoa, rồi
- chỉ số hàng = `ord(chữ cái) - ord("A")` (C → 2),
- chỉ số ghế = `số - 1` (5 → 4),
- hợp lệ khi `0 <= hàng < R` và `0 <= ghế < C`. Chiều ngược lại: tên ghế = `chr(65 + hàng)` ghép với `ghế + 1`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`parse_seat` + `book`) | O(1) | Tính chỉ số bằng phép tính, rồi truy cập `hall[hàng][ghế]` trực tiếp; không phụ thuộc R, C |
| Đếm ghế trống (`free_count`) | O(R·C) | Phải xét mọi ô một lần (`count` trên từng hàng) |
| Tìm khối ghế (`find_block`) | O(R·C) | Mỗi hàng duyệt một lượt với biến đếm `run`, không lặp lại với từng vị trí bắt đầu (cách đó là O(R·C·k)); tệ nhất không có khối thì quét hết mọi ô |
