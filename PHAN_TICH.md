# Bài 9 · Hàng chờ phát nhạc Zing MP3

## 1. Đầu vào và đầu ra

| Chức năng | Đầu vào | Kết quả |
|---|---|---|
| `add_song(code, title)` | Hai chuỗi | Cắt khoảng trắng ở hai đầu, viết hoa mã, nối bài vào cuối và trả thông báo “Đã thêm”. Mã đã có trả “Bài … đã có trong hàng chờ.” |
| `play_next()` | Không có | Gỡ bài ở đầu, trả thông báo “Đang phát”. Nếu rỗng, trả “Hàng chờ đang trống, không có bài để phát.” |
| `remove_song(code)` | Chuỗi mã bài | Chuẩn hóa mã, gỡ nút khớp và trả “Đã bỏ”. Nếu không có, báo “Không tìm thấy bài … trong hàng chờ.” |
| `to_lines()` | Không có | Trả list các dòng theo thứ tự phát, đánh số từ 1. Nếu rỗng, trả `["Hàng chờ đang trống."]`. |

## 2. Nối lại danh sách khi bỏ bài

Khi duyệt, `current` giữ nút đang xét và `previous` giữ nút đứng trước. Cần sửa `head` khi bỏ bài đầu và sửa `tail` khi bỏ bài cuối.

```text
Bỏ A ở đầu
  head → A → B → C → None, tail = C
  head ─────→ B → C → None, tail = C

Bỏ B ở giữa
  head → A → B → C → None, tail = C
  head → A ─────→ C → None, tail = C

Bỏ C ở cuối
  head → A → B → C → None, tail = C
  head → A → B ─────→ None, tail = B
```

Nếu chỉ có một nút, khi bỏ hoặc phát bài đó thì cả `head` và `tail` đều thành `None`. Nếu bỏ nút cuối mà quên cập nhật `tail`, lần thêm tiếp theo sẽ nối vào nút đã rời hàng.

## 3. Các bước thực hiện

**Thêm bài.** Chuẩn hóa mã và tên. Kiểm tra mã trong tập `_codes` để phát hiện trùng mà không phải duyệt hàng. Tạo nút, đặt nó làm `head` nếu hàng rỗng hoặc nối sau `tail` cũ. Cập nhật `tail`, thêm mã vào tập và tăng `size`.

**Bỏ bài.** Chuẩn hóa mã, đi từ `head` bằng `current` và `previous`. Nếu không tìm thấy thì giữ nguyên hàng. Nếu tìm thấy đầu hàng, chuyển `head` tới nút sau, còn lại thì gán `previous.next = current.next`. Nếu gỡ nút cuối thì cho `tail = previous`. Xóa mã khỏi tập và giảm `size`. Lấy bài để phát cũng xóa mã khỏi tập để có thể thêm bài đó lại sau này.

## 4. Độ phức tạp

| Thao tác | Thời gian theo số bài n | Lý do |
|---|---|---|
| `add_song` | O(1) trung bình phân bổ | Kiểm tra và thêm mã bằng tập băm, nối trực tiếp qua `tail`. |
| `play_next` | O(1) trung bình | Gỡ ngay `head` và xóa mã tương ứng khỏi tập băm. |
| `remove_song` | O(n) trong trường hợp xấu nhất khi duyệt | Có thể phải đi hết hàng để tìm nút và nút đứng trước. |
| `to_lines` | O(n) | Duyệt hàng một lần, tạo một dòng cho mỗi bài. |

Tính theo số bài với độ dài chuỗi cố định. Danh sách liên kết lưu thứ tự, tập mã dùng thêm O(n) bộ nhớ để phát hiện trùng. List chỉ xuất hiện ở giá trị trả về của `to_lines`.

## 5. Kiểm thử

| Dữ liệu hoặc thao tác | Mong đợi | Chạy thực tế |
|---|---|---|
| Thêm mã “ zm002 ” và tên “ Mưa đêm ” | “Đã thêm: ZM002 - Mưa đêm” | Đúng mẫu |
| Thêm lại zm001 vào hàng có ZM001 | Báo trùng, số bài giữ nguyên | Đúng mẫu, còn 3 |
| Phát khi rỗng | Báo rỗng, đầu và cuối là None | Đúng mẫu |
| Bỏ ZM999 không có trong hàng | Báo không tìm thấy, số bài giữ nguyên | Đúng mẫu, còn 3 |
| Bỏ ZM003 ở cuối, thêm ZM004 | Hàng theo thứ tự ZM001, ZM002, ZM004 | Đúng thứ tự |
| Xóa giữa, đầu, cuối và nút duy nhất | Liên kết đúng, xóa hết thì cả hai đầu là None và size bằng 0 | Đạt cả bốn tình huống |
| Thêm lại mã sau khi bỏ hoặc phát | Mã vừa gỡ có thể thêm lại | Đạt cả hai |

Chạy `python -B hang_cho.py` cho đúng 16 dòng mẫu. Chạy `python -B -m pytest -q -p no:cacheprovider` đạt **7/7 test**.
