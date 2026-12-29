# Phân tích và thiết kế: báo cáo sản lượng Vinamilk

Ký hiệu: `n` là số ngày, `q` là số yêu cầu `T`, `L = b - a + 1` là số ngày của một khoảng, `k` là độ dài kỳ.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu | lựa chọn (chuỗi) `1`..`4` | chạy chức năng tương ứng | Khác 1..4, kể cả Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| 1. Xem sản lượng | không có | mỗi ngày một dòng, cuối cùng `Có <n> ngày` | không có |
| 2. Chạy loạt yêu cầu | chuỗi `T a b` hoặc `K k`, cách nhau bởi `;` | mỗi yêu cầu một dòng, cuối cùng `Đã chạy <m> yêu cầu` | xem bảng dưới |
| 3. Đo hai bản | không có | bảng `n \| bản cũ (ms) \| bản mới (ms)` | không có |
| 4. Thoát | không có | `Tạm biệt!` | hết dữ liệu nhập hoặc Ctrl+C cũng thoát êm |

Các trường hợp của chức năng 2:

| Trường hợp | Nhập | Kết quả |
|---|---|---|
| Thường | `T 6 8; K 3` | `Ngày 6 đến 8: 1120 nghìn hộp` và `Kỳ 3 ngày cao nhất: ngày 6 đến 8, 1120 nghìn hộp` |
| Bẫy 1: bằng nhau, ngày sản lượng 0 | `[7, 7, 7]` với `K 1`; `[0, 0]` với `K 2` | chọn kỳ sớm nhất: ngày 1; kỳ tổng 0 vẫn hợp lệ |
| Bẫy 2: một ngày, kỳ bằng cả dữ liệu | `T 4 4`; `K 12` | tổng 0; đúng một kỳ (ngày 1 đến 12, 3580) |
| Bẫy 3: yêu cầu sai | `T 3 7; T 9 2` | `Lỗi: Yêu cầu thứ 2 không hợp lệ: T 9 2`, không chạy yêu cầu nào |
| Bẫy 3: không có gì | `;` hoặc Enter | `Lỗi: Chưa nhập yêu cầu nào` |
| Bẫy 4: dựng một lần | nhiều yêu cầu | `build_prefix` được gọi đúng 1 lần |
| Bẫy 5: dữ liệu lớn | 300.000 ngày, 100.000 yêu cầu (chủ yếu là `T`) | xong trong 3 giây |

Đoạn rỗng giữa hai dấu `;` được bỏ qua và không tính vào số thứ tự.

## 2. Luồng chương trình

```
output = make_output()
lặp:
    in menu, đọc lựa chọn
    nếu 1: in từng ngày, in số ngày
    nếu 2: đọc chuỗi
           requests = parse_requests(chuỗi, n)    # sai thì ném ValueError
           results = fast_report(output, requests)
           in từng kết quả, in số yêu cầu
    nếu 3: in bảng từ benchmark()
    nếu 4: in "Tạm biệt!", dừng
    ngược lại: báo lựa chọn không hợp lệ
    bắt ValueError: in "Lỗi: <thông báo>"

fast_report:
    prefix = build_prefix(output)                 # một lần, ngoài vòng lặp
    với mỗi yêu cầu:
        T: prefix[b] - prefix[a-1]
        K: duyệt ngày bắt đầu s, giữ kỳ có tổng lớn hơn hẳn
```

Vì `parse_requests` kiểm tra hết cả loạt rồi mới trả về, chỉ cần một yêu cầu sai là không yêu cầu nào được chạy.

## 3. Số phép cộng của bản cũ

| Hàm | Số phép cộng vào tổng |
|---|---|
| `slow_total` | `L`, nhiều nhất `n`: O(L) |
| `slow_best` | `(n - k + 1) * k`; lớn nhất khi `k` khoảng `n/2`, xấp xỉ `n²/4`: O(n²) |
| `slow_report` | tổng của mọi yêu cầu: O(q·n) cộng O((n - k + 1)·k) cho mỗi yêu cầu `K` |

Với dữ liệu của `benchmark` (200 yêu cầu `T`, hai yêu cầu `K` là `n/4` và `n/2`):

| n | Bản cũ (phép cộng) | Bản mới (phép cộng và trừ) |
|---|---|---|
| 2.000 | 1.885.562 | 4.702 |
| 4.000 | 7.258.524 | 9.202 |
| 8.000 | 28.499.692 | 18.202 |

## 4. Thiết kế bản mới và Big-O

Mảng cộng dồn: `P[0] = 0`, `P[i] = P[i-1] + output[i-1]`, tức `P[i]` là tổng `i` ngày đầu.

- Tổng từ ngày `a` đến `b`: `P[b] - P[a-1]`.
- Kỳ `k` ngày bắt đầu ở ngày `s`: `P[s+k-1] - P[s-1]`, với `s` từ 1 đến `n-k+1`.

| Hàm | Thời gian | Bộ nhớ thêm |
|---|---|---|
| `build_prefix` | O(n) | O(n) |
| `fast_total` | O(1) | O(1) |
| `fast_best` | O(n - k + 1) | O(1) |
| `fast_report` | O(n + q + tổng (n - k + 1) của các yêu cầu `K`) | O(n + số yêu cầu) |

Dựng mảng ngoài vòng lặp vì sản lượng không đổi trong cả loạt: dựng một lần tốn O(n). Nếu dựng lại cho từng yêu cầu thì thành O(q·n), với 100.000 × 300.000 = 3·10¹⁰ phép cộng, không nhanh hơn bản cũ.

Giới hạn: mỗi yêu cầu `K` vẫn phải duyệt O(n). Loạt có rất nhiều yêu cầu `K` trên dữ liệu lớn sẽ không đạt mốc 3 giây; mảng cộng dồn chỉ làm yêu cầu `T` thành O(1).

## 5. Vì sao cùng kết quả

- `P[b]` gồm các ngày 1..b, `P[a-1]` gồm các ngày 1..a-1. Trừ nhau còn đúng các ngày a..b, là các số mà `slow_total` cộng.
- `a = 1` không phải trường hợp riêng vì `P[0] = 0`.
- `fast_best` duyệt ngày bắt đầu theo cùng thứ tự với `slow_best` và chỉ thay khi `total > best_total`, nên bằng nhau vẫn giữ kỳ sớm nhất.
- Kỳ đầu tiên được lấy làm mốc ngay, nên dữ liệu toàn 0 vẫn trả về `(1, 0)`.
- Sản lượng là số nguyên nên phép trừ không có sai số làm tròn.

## 6. Số đo bản cũ và bản mới

Phiên bản Python, máy đo: Python 3.12.3, Intel Xeon 2.10 GHz (máy ảo Linux, 1 nhân).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 2.000 | 86.0 | 0.26 |
| 4.000 | 344.1 | 0.54 |
| 8.000 | 1307.3 | 1.09 |

| Khi n gấp đôi | Bản cũ | Bản mới |
|---|---|---|
| 2.000 → 4.000 | 4,0 lần | 2,1 lần |
| 4.000 → 8.000 | 3,8 lần | 2,0 lần |

Bản cũ tăng khoảng 4 lần, khớp O(n²) do hai yêu cầu `K`. Bản mới tăng khoảng 2 lần, khớp O(n).

## 7. Nghiên cứu mở rộng: itertools.accumulate (nguồn đã đọc)

`accumulate(iterable)` trả về lần lượt các tổng dồn. Tham số `initial` (có từ Python 3.8) đặt một giá trị ở đầu, nên kết quả dài hơn dữ liệu một phần tử. Vì vậy `list(accumulate(output, initial=0))` cho đúng mảng cộng dồn có số 0 ở đầu (xem `nghien_cuu.py`).

Đo bằng `python nghien_cuu.py`, lấy lần nhanh nhất trong 7 lần:

| n | Tự viết (ms) | accumulate (ms) | Tự viết / accumulate |
|---|---|---|---|
| 10.000 | 0.30 | 0.28 | 1,1 |
| 100.000 | 3.55 | 2.71 | 1,3 |
| 1.000.000 | 41.96 | 34.72 | 1,2 |

Cả hai đều O(n); `accumulate` nhanh hơn một chút trên máy đo vì vòng lặp của nó chạy bằng mã C.

- Dùng hàm thư viện khi chỉ cần cộng dồn thông thường: ngắn, ít chỗ sai chỉ số.
- Tự viết khi đang học cách làm, khi mỗi bước cần thêm điều kiện hay tính nhiều mảng cùng lúc, hoặc khi phải chạy trên Python cũ hơn 3.8.

Nguồn:

- Tài liệu Python, mục `itertools.accumulate`: https://docs.python.org/3/library/itertools.html#itertools.accumulate
- Mã nguồn của trang tài liệu trên: https://docs.python.org/3/_sources/library/itertools.rst.txt
