"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách tiêm chờ tiêm của trung tâm VaxPoint.

Khách tiêm đến trước được tiêm trước. Mỗi phần tử trong hàng là mã tiêm chủng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (khách tiêm sắp được tiêm)
        self.tail = None    # node cuối hàng (khách tiêm vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1
    
    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value
    
    def size(self):
        return self._size
    

    def roi_hang(self, value):
        current = self.head
        previous = None

        # Tìm node đầu tiên có giá trị value
        while current is not None:
            if current.value == value:

                # Trường hợp node cần xóa ở đầu hàng
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                # Trường hợp node cần xóa ở cuối hàng
                if current == self.tail:
                    self.tail = previous

                # Cập nhật số lượng phần tử
                self._size -= 1

                return True

            previous = current
            current = current.next

        # Không tìm thấy value
        return False
