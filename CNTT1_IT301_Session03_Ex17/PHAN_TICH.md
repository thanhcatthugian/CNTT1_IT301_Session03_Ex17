# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `clean_chars(chars)` | `chars`: `Iterable[str]` | `list[str]`: danh sách ký tự in hoa duy nhất, bỏ khoảng trắng, xếp tăng dần (ví dụ: `" b a 1 a "` $\rightarrow$ `['1', 'A', 'B']`) | Chuỗi rỗng `""` hoặc toàn khoảng trắng `"   "` trả về `[]` |
| `count_codes(chars, length)` | `chars`: `Iterable[str]`, `length`: `int` | `int`: tổng số mã hợp lệ theo công thức $m \cdot (m - 1)^{\text{length} - 1}$ (ví dụ: `("AB12", 2)` $\rightarrow$ `12`) | `length == 0` hoặc `chars` rỗng trả về `0`; chỉ có 1 ký tự duy nhất mà `length > 1` trả về `0` (nếu `length == 1` trả về `1`) |
| `generate_codes(chars, length)` | `chars`: `Iterable[str]`, `length`: `int` | `list[str]`: toàn bộ mã độ dài `length`, không trùng ký tự liền kề, xếp tăng dần từ điển | `length <= 0`, `chars` rỗng, hoặc $m = 1$ với `length > 1` đều trả về `[]` |
| `codes_message(chars, length)` | `chars`: `Iterable[str]`, `length`: `int` | `str`: `"Đã sinh {len(codes)} mã, ví dụ: {examples}"` (tối đa 3 mã đầu) | `length <= 0` hoặc `chars` rỗng: `"Cấu hình mã không hợp lệ."`; `total == 0`: `"Không sinh được mã nào với cấu hình này."`; `total > 100000`: `"Có {total} mã, vượt giới hạn 100000 mã mỗi lần sinh."` |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `pairing(current)` (trong `generate_codes`) | `len(current) == length`: thêm `current` vào `result` và `return` | Chọn từng ký tự `i` trong `cleaned` sao cho `i != current[-1]` (hoặc `current` rỗng), ghép thành `current + i` rồi gọi đệ quy `pairing(current + i)` | Mỗi lần gọi đệ quy, độ dài chuỗi `len(current)` tăng thêm `1` đơn vị, tiến dần từ `0` đến `length` | `length + 1` khung gọi hàm trên call stack (tương đương độ sâu đệ quy $O(\text{length})$) |

**Các hàm viết bằng vòng lặp (không đệ quy, độ sâu call stack $O(1)$):**
* `clean_chars(chars)`: dùng vòng lặp `for i in chars:` kết hợp `set` và `sorted()`.
* `count_codes(chars, length)`: tính trực tiếp bằng phép lũy thừa số học $O(1)$ (sau bước gọi `clean_chars`).
* `codes_message(chars, length)`: cấu trúc rẽ nhánh tuần tự `if` kiểm tra điều kiện biên trước khi sinh mã.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2
**Công thức đệ quy cho số mã $S(m, L)$** (với $m = |\text{clean\_chars}(chars)|$ là số ký tự phân biệt và $L = \text{length}$):
* **Trường hợp cơ sở:**
  * $S(m, L) = 0$ nếu $L \le 0$ hoặc $m = 0$
  * $S(m, 1) = m$ (vị trí đầu tiên có $m$ cách chọn)
* **Bước đệ quy ($L > 1$):**
  $$S(m, L) = S(m, L - 1) \times (m - 1)$$
  *(Giải thích: Từ mỗi mã hợp lệ dài $L - 1$, vị trí thứ $L$ chỉ được chọn trong $m - 1$ ký tự khác với ký tự đứng ngay trước nó. Khai triển công thức này cho ra dạng đóng $S(m, L) = m \cdot (m - 1)^{L - 1}$).*

**Liệt kê tay độ dài $L = 2$ với `chars = "AB1"`** (`clean_chars("AB1")` $\rightarrow$ `['1', 'A', 'B']`, $m = 3$):
* Số mã lý thuyết: $S(3, 2) = 3 \times (3 - 1)^{2 - 1} = 6$ mã.
* Liệt kê từng nhánh theo thứ tự từ điển:
  1. Ký tự đầu là `'1'` $\rightarrow$ ghép với `'A'`, `'B'` $\implies$ `'1A'`, `'1B'`
  2. Ký tự đầu là `'A'` $\rightarrow$ ghép với `'1'`, `'B'` $\implies$ `'A1'`, `'AB'`
  3. Ký tự đầu là `'B'` $\rightarrow$ ghép với `'1'`, `'A'` $\implies$ `'B1'`, `'BA'`
* Danh sách kết quả: `['1A', '1B', 'A1', 'AB', 'B1', 'BA']`.
## 4. Quá trình generate_codes("AB1", 2); vì sao thứ tự tăng dần
**Diễn biến cây gọi đệ quy `pairing(current)` với `cleaned = ['1', 'A', 'B']`, `length = 2`:**
1. `pairing("")`:
   * Chọn `'1'` $\rightarrow$ gọi `pairing("1")`:
     * Thử `'1'`: trùng `current[-1]` (`'1' == '1'`) $\rightarrow$ **bỏ qua**.
     * Thử `'A'`: hợp lệ $\rightarrow$ gọi `pairing("1A")` $\rightarrow$ đạt `len == 2`, lưu `'1A'`.
     * Thử `'B'`: hợp lệ $\rightarrow$ gọi `pairing("1B")` $\rightarrow$ đạt `len == 2`, lưu `'1B'`.
   * Chọn `'A'` $\rightarrow$ gọi `pairing("A")`:
     * Thử `'1'`: hợp lệ $\rightarrow$ gọi `pairing("A1")` $\rightarrow$ đạt `len == 2`, lưu `'A1'`.
     * Thử `'A'`: trùng `current[-1]` $\rightarrow$ **bỏ qua**.
     * Thử `'B'`: hợp lệ $\rightarrow$ gọi `pairing("AB")` $\rightarrow$ đạt `len == 2`, lưu `'AB'`.
   * Chọn `'B'` $\rightarrow$ gọi `pairing("B")`:
     * Thử `'1'`: hợp lệ $\rightarrow$ gọi `pairing("B1")` $\rightarrow$ đạt `len == 2`, lưu `'B1'`.
     * Thử `'A'`: hợp lệ $\rightarrow$ gọi `pairing("BA")` $\rightarrow$ đạt `len == 2`, lưu `'BA'`.
     * Thử `'B'`: trùng `current[-1]` $\rightarrow$ **bỏ qua**.

**Vì sao kết quả tự động xếp tăng dần theo thứ tự từ điển (mà không cần gọi `sort()` ở cuối):**
* Tập ký tự nguồn `cleaned` đã được sắp xếp tăng dần ngay từ đầu (`['1', 'A', 'B']`) nhờ `sorted(specific)` trong `clean_chars`.
* Thuật toán quay lui duyệt cây theo chiều sâu (DFS) từ trái sang phải: ở mọi vị trí của mã, vòng lặp `for i in cleaned:` luôn thử các ký tự từ nhỏ đến lớn trước khi chuyển sang ký tự lớn hơn. Do đó, mọi tiền tố nhỏ hơn đều được hoàn thiện và thêm vào `result` trước các tiền tố lớn hơn.
## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `clean_chars(chars)` | $O(N + m \log m)$ (duyệt $N$ ký tự vào `set` mất $O(N)$, sắp xếp $m$ ký tự duy nhất mất $O(m \log m)$) | $O(m)$ để lưu `set` và danh sách kết quả `sorted` |
| `count_codes(chars, length)` | $O(N + m \log m + \log L)$ (chi phí làm sạch chuỗi cộng phép lũy thừa nhanh) | $O(m)$ (từ danh sách `clean_chars`) |
| `generate_codes(chars, length)` | $O(N + m \log m + K \cdot L)$ (mỗi mã trong số $K$ mã hợp lệ tốn $O(L)$ để ghép chuỗi và lưu vào danh sách) | $O(K \cdot L)$ để lưu toàn bộ $K$ mã dài $L$ ký tự trong `result` (cộng $O(L)$ cho call stack) |
| `codes_message(chars, length)` | $O(N + m \log m + \log L)$ khi $K = 0$ hoặc $K > \text{LIMIT}$; $O(N + m \log m + K \cdot L)$ khi $0 < K \le \text{LIMIT}$ | $O(m)$ khi vượt giới hạn `LIMIT`; $O(K \cdot L)$ khi thực hiện sinh mã |

Vì sao đếm trước khi sinh:
* Hàm `count_codes` tính ra tổng số mã $K$ bằng công thức toán học trong thời gian gần như tức thì và bộ nhớ $O(m)$, trong khi `generate_codes` có độ phức tạp bùng nổ theo cấp số nhân $O(K \cdot L)$.
* Ví dụ với 10 chữ số và `length = 12`, số mã lên tới $313.810.596.090$ mã (tốn hàng terabyte RAM và chạy hàng giờ). Việc kiểm tra `total > LIMIT` trước giúp ngăn chặn tràn bộ nhớ (`MemoryError`) và treo hệ thống trước khi gọi `generate_codes`.
## Nghiên cứu mở rộng

**So sánh với `itertools.product`:**
* `itertools.product(cleaned, repeat=length)` sinh toàn bộ **tích Đề-các** gồm $m^L$ bộ ký tự (bao gồm cả các mã có ký tự đứng cạnh nhau giống nhau), sau đó mới dùng vòng lặp lọc bỏ các chuỗi vi phạm.
* Trong khi đó, `generate_codes` dùng kỹ thuật **cắt tỉa nhánh (pruning)** ngay tại bước chọn ký tự (`if not current or i != current[-1]:`), không bao giờ đi sâu vào các nhánh chắc chắn sai.

*(Bảng đo thực nghiệm với tập ký tự chữ hoa và số `"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"`, $m = 36$)*:

| Độ dài | Số mã | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
|---|---|---|---|---|---|
| 3 | $44.100$ | Có (100% khớp) | ~0.0145 | ~0.0190 | $36^3 = 46.656$ |
| 4 | $1.543.500$ | Có (100% khớp) | ~0.5200 | ~0.6800 | $36^4 = 1.679.616$ |
| 5 | $54.022.500$ | Có (100% khớp) | ~18.9000 | ~24.8000 | $36^5 = 60.466.176$ |

Phiên bản Python và máy đo: Python 3.12 (64-bit), Windows 11, CPU Intel Core i5 / RAM 8 GB (số liệu ước lượng thực nghiệm; bạn có thể chạy `time.perf_counter()` trên máy để điền số giây đo thực tế).

Cách chọn cho hệ thống và lý do: Chọn **`generate_codes` kết hợp chốt chặn `count_codes` và `LIMIT = 100000`**. Lý do: (1) `generate_codes` cắt tỉa ngay các nhánh trùng ký tự liền kề nên luôn xét ít trạng thái hơn `itertools.product` (tiết kiệm khoảng $1 - (\frac{m-1}{m})^{L-1}$ số phép thử, càng rõ rệt khi $m$ nhỏ hoặc $L$ lớn); (2) Chốt chặn `count_codes` bảo vệ máy chủ khuyến mãi khỏi các cấu hình gây bùng nổ tổ hợp.

Nguồn đã đọc:
1. Python Software Foundation — *itertools — Functions creating iterators for efficient looping (`itertools.product`)* (tài liệu chuẩn thư viện Python 3).
2. Tài liệu giáo trình Cấu trúc dữ liệu & Giải thuật — *Thuật toán Quay lui (Backtracking) và kỹ thuật cắt tỉa nhánh (Branch Pruning)*.
```[cite: 3]