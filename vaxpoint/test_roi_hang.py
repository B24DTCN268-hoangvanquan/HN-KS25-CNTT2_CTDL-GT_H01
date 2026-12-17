"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VX01")
    q.enqueue("VX02")
    q.enqueue("VX03")

    ket_qua = q.roi_hang("VX03")

    assert ket_qua is True
    assert q.to_list() == ["VX01", "VX02"]
    assert q.size() == 2
    assert q.tail is not None and q.tail.value == "VX02"

    # Kiểm tra thêm mới vào cuối sau khi rời cuối hàng
    q.enqueue("VX04")
    assert q.to_list() == ["VX01", "VX02", "VX04"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VX01")
    q.enqueue("VX02")
    q.enqueue("VX03")

    ket_qua = q.roi_hang("VX01")

    assert ket_qua is True
    assert q.to_list() == ["VX02", "VX03"]
    assert q.size() == 2
    assert q.head is not None and q.head.value == "VX02"

    # Kiểm tra lấy khách tiếp theo bằng dequeue
    assert q.dequeue() == "VX02"
    assert q.to_list() == ["VX03"]
    assert q.size() == 1
