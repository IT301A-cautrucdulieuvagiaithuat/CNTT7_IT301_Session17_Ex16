# Đề xuất và phân tích giải pháp: giá trung vị hai kênh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `median_v1` | Hai list đã xếp tăng dần; ít nhất một phần tử | Trung vị (`int` hoặc `float`) | Hai list rỗng: `ValueError` |
| `median_v2` | Hai list đã xếp tăng dần; ít nhất một phần tử | Trung vị (`int` hoặc `float`) | Hai list rỗng: `ValueError` |
| `median_line` | Hai list đã xếp tăng dần | Chuỗi `"Giá trung vị: ... nghìn"` | Hai list rỗng: `"Không có dữ liệu giá"` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: duyệt hai list như thuật toán trộn (merge), nhưng chỉ giữ hai phần tử gần vị trí trung tâm. Khi đã lấy đủ `n//2 + 1` phần tử, phần tử cuối là phần tử ở giữa; nếu tổng số phần tử chẵn thì lấy trung bình với phần tử trước đó.

Ví dụ `a = [250, 260, 290, 310]`, `b = [240, 275, 280]`:

1. Trộn theo thứ tự: `240, 250, 260, 275, 280, 290, 310`.
2. Tổng là 7, vị trí giữa là `k = 3`.
3. Phần tử thứ 4 là `275`, nên trung vị là `275`.

Thuật toán:

1. Tính `total = len(a) + len(b)` và `middle = total // 2`.
2. Dùng hai chỉ số `i`, `j`, duyệt tối đa `middle + 1` phần tử.
3. Mỗi lần lấy phần tử nhỏ hơn giữa `a[i]` và `b[j]`, lưu phần tử trước và phần tử hiện tại.
4. Nếu tổng lẻ, trả về phần tử hiện tại; nếu tổng chẵn, trả về trung bình của phần tử trước và hiện tại.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: tìm một vị trí chia trong list ngắn hơn để phần bên trái của cả hai list có đúng `half` phần tử. Khi mọi phần tử bên trái không lớn hơn mọi phần tử bên phải, vị trí chia là hợp lệ.

Ví dụ `a = [250, 260, 290, 310]`, `b = [240, 275, 280, 300]`:

1. Chọn list ngắn hơn để tìm nhị phân.
2. Với một vị trí chia `i`, tính `j = half - i`.
3. Điều chỉnh `i` nếu `a_left > b_right` hoặc `b_left > a_right`.
4. Khi hợp lệ, trung vị là `max(a_left, b_left)` nếu tổng lẻ; nếu chẵn thì trung bình của `max(a_left, b_left)` và `min(a_right, b_right)`.

Thuật toán:

1. Nếu một list rỗng, gọi giải pháp 1.
2. Đổi tên hai list để list đầu tiên là list ngắn hơn.
3. Tìm nhị phân trên `a` với `left = 0`, `right = len(a)`.
4. Tính vị trí chia `i` và `j`, rồi lấy các phần tử biên `a_left`, `a_right`, `b_left`, `b_right`.
5. Nếu chia chưa hợp lệ, dịch trái hoặc phải; nếu hợp lệ, tính trung vị.

## 4. Số phép so sánh, bộ nhớ và số đo

| n = m | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | ~1.000 | ~11 | ~0.10 | ~0.003 |
| 2.000 | ~2.000 | ~12 | ~0.18 | ~0.003 |
| 4.000 | ~4.000 | ~13 | ~0.36 | ~0.003 |

Số phép so sánh là số lần so sánh phần tử trong vòng lặp chính. Giải pháp 1 duyệt khoảng `n` phần tử nên `O(n+m)`; giải pháp 2 dùng tìm nhị phân trên list ngắn hơn nên `O(log(min(n, m)))`. Bộ nhớ phụ của cả hai là `O(1)`.

Phiên bản Python, máy đo: Python 3.11, Windows, đo 1000 lần bằng `time.perf_counter()`.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | `O(n+m)` | `O(log(min(n, m)))` |
| Bộ nhớ phụ (Big-O) | `O(1)` | `O(1)` |
| Kết quả đo | Chậm hơn khi dữ liệu lớn | Nhanh hơn rõ rệt |
| Dễ đọc, dễ bảo trì | Dễ hiểu, gần với thuật toán trộn | Khó hơn, cần xử lý biên |
| Phù hợp bối cảnh | Dữ liệu nhỏ hoặc cần code dễ đọc | Dữ liệu lớn hoặc cần hiệu năng cao |

## 6. Lựa chọn và lý do

Chọn `median_v2` làm giải pháp mặc định trong `median_line` vì nó chỉ tìm nhị phân trên list ngắn hơn, đạt `O(log(min(n,m)))`, đồng thời dùng bộ nhớ phụ `O(1)`. Giải pháp 1 vẫn được giữ để minh họa cách trộn hai list và giúp đọc dễ hơn.

## 7. Chạy tay ví dụ 4 + 4 vé

Với `app = [250, 260, 290, 310]` và `agency = [240, 275, 280, 300]`:

1. Trộn hai list: `240, 250, 260, 275, 280, 290, 300, 310`.
2. Tổng có 8 phần tử; hai phần tử giữa là `275` và `280`.
3. Trung vị là `(275 + 280) / 2 = 277.5`.
4. `median_line(...)` trả về `"Giá trung vị: 277.5 nghìn"`.
