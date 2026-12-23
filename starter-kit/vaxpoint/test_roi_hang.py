"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    for ma in ["VX01", "VX02", "VX03"]:
        q.enqueue(ma)

    assert q.roi_hang("VX03") is True
    assert q.to_list() == ["VX01", "VX02"]
    assert q.size() == 2
    assert q.head.value == "VX01"
    assert q.tail.value == "VX02"
    assert q.tail.next is None

    # Kiểm tra enqueue sau khi xóa cuối hàng vẫn cập nhật đúng tail
    q.enqueue("VX04")
    assert q.to_list() == ["VX01", "VX02", "VX04"]
    assert q.tail.value == "VX04"
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    for ma in ["VX01", "VX02", "VX03"]:
        q.enqueue(ma)

    assert q.roi_hang("VX01") is True
    assert q.to_list() == ["VX02", "VX03"]
    assert q.size() == 2
    assert q.head.value == "VX02"
    assert q.tail.value == "VX03"

    # Trường hợp hàng chỉ có 1 phần tử
    q_single = LinkedQueue()
    q_single.enqueue("VX99")
    assert q_single.roi_hang("VX99") is True
    assert q_single.is_empty() is True
    assert q_single.head is None
    assert q_single.tail is None
    assert q_single.size() == 0


def test_roi_khach_tiem_giua_hang_va_khong_ton_tai():
    q = LinkedQueue()
    for ma in ["VX01", "VX02", "VX01", "VX03"]:
        q.enqueue(ma)

    # Chỉ xóa node đầu tiên khớp giá trị
    assert q.roi_hang("VX01") is True
    assert q.to_list() == ["VX02", "VX01", "VX03"]
    assert q.size() == 3

    # Không có thì trả False và giữ nguyên hàng
    assert q.roi_hang("VX404") is False
    assert q.to_list() == ["VX02", "VX01", "VX03"]
    assert q.size() == 3
    assert q.head.value == "VX02"
    assert q.tail.value == "VX03"


def test_roi_hang_rong():
    q = LinkedQueue()
    assert q.roi_hang("VX01") is False
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None