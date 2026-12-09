"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self._codes = set()

    def add_song(self, code, title):
        """Dùng tập mã kiểm tra trùng, rồi nối nút mới vào tail."""
        code = code.strip().upper()
        title = title.strip()
        if code in self._codes:
            return f"Bài {code} đã có trong hàng chờ."

        node = Node(f"{code} - {title}")
        node.code = code
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._codes.add(code)
        self.size += 1
        return f"Đã thêm: {node.value}"

    def play_next(self):
        """Gỡ nút đầu và xóa tail khi hàng chỉ còn một bài."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self._codes.remove(node.code)
        self.size -= 1
        return f"Đang phát: {node.value}"

    def remove_song(self, code):
        """Tìm nút và nút đứng trước để nối lại hàng, cập nhật tail nếu cần."""
        code = code.strip().upper()
        previous = None
        current = self.head
        while current is not None and current.code != code:
            previous = current
            current = current.next

        if current is None:
            return f"Không tìm thấy bài {code} trong hàng chờ."

        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next
        if current is self.tail:
            self.tail = previous
        self._codes.remove(code)
        self.size -= 1
        return f"Đã bỏ: {current.value}"

    def to_lines(self):
        """Trả về các dòng đánh số từ 1 theo thứ tự phát."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current = self.head
        while current is not None:
            lines.append(f"{len(lines) + 1}. {current.value}")
            current = current.next
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
