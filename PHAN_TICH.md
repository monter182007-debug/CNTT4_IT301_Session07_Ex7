# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp sai / biên |
|---|---|---|---|
| Ghi lượt | Danh sách lượt và mã người dùng | Thêm mã vào cuối danh sách, báo tổng số lượt | Mã trống, có chữ, âm hoặc lớn hơn 999999 báo `Mã người dùng phải là số từ 0 đến 999999`. Mã `0` và `999999` hợp lệ; `000003` được lưu là `3`. |
| Danh sách người chơi | Danh sách lượt và lựa chọn giải pháp | Danh sách mã không lặp, theo thứ tự xuất hiện đầu tiên; in tối đa 10 mã đầu, đủ 6 chữ số | Danh sách rỗng trả về `[]`. Lựa chọn giải pháp sai in `Lựa chọn không hợp lệ.` |
| Số lượt của một người | Danh sách lượt và mã người dùng | Số lần mã xuất hiện | Mã hợp lệ nhưng chưa xuất hiện trả về `0`; mã sai báo lỗi như chức năng ghi lượt. |
| Đo hai giải pháp | Các giá trị n | Thời gian chạy từng giải pháp, tính bằng mili giây | Danh sách lượt không bị thay đổi. |
| Menu / thoát | Lựa chọn trên menu | Chạy chức năng đã chọn; lựa chọn 5 in `Đã khóa minigame. Tạm biệt!` | Lựa chọn chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

## 2. Luồng chương trình

1. Tạo danh sách lượt mẫu.
2. In menu và đọc lựa chọn.
3. Nếu chọn ghi lượt hoặc đếm lượt, kiểm tra mã người dùng.
4. Nếu chọn danh sách người chơi, hỏi chọn giải pháp 1 hoặc 2.
5. Nếu chọn đo, chạy hai giải pháp trên từng cỡ dữ liệu rồi in kết quả.
6. Nếu chọn thoát, kết thúc chương trình.

## 3. Hai giải pháp

8 lượt mẫu:

```text
100245, 532001, 100245, 777777, 532001, 100245, 000003, 888120
```

Kết quả của cả hai giải pháp:

```text
100245, 532001, 777777, 000003, 888120
```

### Giải pháp 1

Đọc từng lượt. Nếu mã chưa có trong danh sách kết quả thì thêm mã vào danh sách.

```text
tạo danh sách kết quả rỗng
với mỗi mã trong danh sách lượt:
    nếu mã chưa có trong danh sách kết quả:
        thêm mã vào danh sách kết quả
trả về danh sách kết quả
```

Nếu n lượt đều có mã khác nhau, cách này phải so sánh `0 + 1 + ... + (n - 1)`, tức `n(n - 1) / 2` lần trong trường hợp xấu nhất. Cách này chỉ dựa vào việc so sánh mã.

### Giải pháp 2

Tạo 1.000.000 ô đánh dấu, mỗi ô ứng với một mã từ `0` đến `999999`. Khi gặp mã lần đầu, đánh dấu ô đó và thêm mã vào kết quả. Gặp lại thì bỏ qua.

```text
tạo các ô đánh dấu, ban đầu đều bằng 0
tạo danh sách kết quả rỗng
với mỗi mã trong danh sách lượt:
    nếu ô ứng với mã bằng 0:
        đánh dấu ô đó
        thêm mã vào danh sách kết quả
trả về danh sách kết quả
```

Ví dụ, `100245` được thêm ở lượt đầu nên các lượt lặp lại không được thêm nữa. Cách này dựa vào giới hạn mã đã biết là `0` đến `999999`, không dùng `dict` hoặc `set`.

## 4. So sánh

Số đo thực hiện một lần trên Python 3.14, Windows. Thời gian có thể khác tùy máy.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | Trường hợp xấu nhất khoảng n² lần so sánh; xem bảng dưới | Nhanh hơn; xử lý 300.000 lượt dưới 1 giây |
| Bộ nhớ phụ (`sys.getsizeof`) | Danh sách kết quả | Mảng đánh dấu và danh sách kết quả; khoảng 2.283.217 byte với 300.000 lượt |
| Độ dễ đọc | Dễ hiểu, giống cách tìm thủ công | Cần hiểu mỗi vị trí trong mảng ứng với một mã |
| Dễ bảo trì | Cách làm đơn giản | Nếu giới hạn mã đổi thì cần đổi kích thước mảng |
| Phù hợp bối cảnh | Phù hợp dữ liệu nhỏ | Phù hợp dữ liệu lớn và mã có giới hạn rõ |

Ước lượng bộ nhớ giải pháp 2: mảng đánh dấu **1.000.057 byte**, danh sách kết quả **1.283.160 byte**. Tổng khoảng **2.283.217 byte (2,18 MiB)**.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 2.000 | 20,7 | 1,3 |
| 4.000 | 98,9 | 2,0 |
| 8.000 | 397,8 | 1,8 |

**Lựa chọn:** dùng giải pháp 2 để xử lý danh sách lớn nhanh hơn. Giữ giải pháp 1 để so sánh hai cách làm.
