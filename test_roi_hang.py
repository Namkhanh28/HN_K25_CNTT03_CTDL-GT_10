"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("BH01")
    q.enqueue("BH02")
    q.enqueue("BH03")

    ket_qua = q.roi_hang("BH03")

    assert ket_qua is True
    assert q.to_list() == ["BH01", "BH02"]
    assert q.size() == 2
    assert q.head.value == "BH01"
    assert q.tail.value == "BH02"


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("BH01")
    q.enqueue("BH02")
    q.enqueue("BH03")

    ket_qua = q.roi_hang("BH01")

    assert ket_qua is True
    assert q.to_list() == ["BH02", "BH03"]
    assert q.size() == 2
    assert q.head.value == "BH02"
    assert q.tail.value == "BH03"
