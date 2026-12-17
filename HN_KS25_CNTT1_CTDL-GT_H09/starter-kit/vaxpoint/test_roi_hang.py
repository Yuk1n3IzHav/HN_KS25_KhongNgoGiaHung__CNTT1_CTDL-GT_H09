"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()

    # Thêm 3 khách tiệm
    q.enqueue("An")
    q.enqueue("Binh")
    q.enqueue("Cuong")

    # Cho khách tiệm cuối hàng rời hàng
    assert q.roi_hang("Cuong") == True

    # Thêm 1 khách tiệm mới
    q.enqueue("Dung")

    # Kiểm tra thứ tự khách tiệm trong hàng
    assert q.dequeue() == "An"
    assert q.dequeue() == "Binh"
    assert q.dequeue() == "Dung"


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()

    # Thêm 2 khách tiệm
    q.enqueue("An")
    q.enqueue("Binh")

    # Cho khách tiệm đầu hàng rời hàng
    assert q.roi_hang("An") == True

    # Kiểm tra khách tiệm tiếp theo được dequeue
    assert q.dequeue() == "Binh"
