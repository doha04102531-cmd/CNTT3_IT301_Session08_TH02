MAX_ITEMS = 5
MAX_NAME_LEN = 40


class Node:
    """Node của danh sách liên kết đơn."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class ContinueList:
    """Danh sách Xem tiếp dùng danh sách liên kết đơn có head và tail."""

    def __init__(self, max_size: int = MAX_ITEMS):
        self.head = None
        self.tail = None
        self._size = 0
        self.max_size = max_size

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self.head is None

    def add_first(self, value: str) -> None:
        """Thêm node mới vào đầu danh sách."""
        new_node = Node(value, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node
        self._size += 1

    def _remove_last(self) -> str | None:
        """Xóa node cuối (tail) và lùi tail về node trước đó."""
        if self.is_empty():
            return None

        removed_value = self.tail.data
        if self.head == self.tail:
            self.head = None
            self.tail = None
            self._size = 0
            return removed_value

        current = self.head
        while current.next is not None and current.next != self.tail:
            current = current.next

        current.next = None
        self.tail = current
        self._size -= 1
        return removed_value

    def remove(self, value: str) -> bool:
        """Xóa phần tử có giá trị khớp với value."""
        if self.is_empty():
            return False

        if self.head.data == value:
            self.head = self.head.next
            self._size -= 1
            if self.head is None:
                self.tail = None
            return True

        prev = self.head
        current = self.head.next
        while current is not None:
            if current.data == value:
                prev.next = current.next
                self._size -= 1
                if current == self.tail:
                    self.tail = prev
                return True
            prev = current
            current = current.next

        return False

    def watch(self, name: str) -> str | None:
        """Mở chương trình: đưa lên đầu, không trùng lặp, tối đa max_size mục."""
        if self.head is not None and self.head.data == name:
            return None

        self.remove(name)
        self.add_first(name)

        removed_oldest = None
        if self._size > self.max_size:
            removed_oldest = self._remove_last()
        return removed_oldest

    def continue_watching(self) -> str | None:
        """Lấy tên chương trình đang đứng đầu danh sách."""
        if self.is_empty():
            return None
        return self.head.data

    def to_text(self) -> str:
        """Chuyển danh sách thành chuỗi biểu diễn."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.data))
            current = current.next
        parts.append("None")
        return " -> ".join(parts)


def to_text(watch_list: ContinueList) -> str:
    """Hàm hỗ trợ chuyển ContinueList sang chuỗi."""
    return watch_list.to_text()


def make_list() -> ContinueList:
    """Khởi tạo danh sách mẫu gồm 4 chương trình."""
    watch_list = ContinueList(max_size=MAX_ITEMS)
    initial_shows = [
        "Phim tối thứ Bảy",
        "Thời sự 19h",
        "V-League vòng 5",
        "Cà phê sáng",
    ]
    for show in initial_shows:
        watch_list.add_first(show)
    return watch_list