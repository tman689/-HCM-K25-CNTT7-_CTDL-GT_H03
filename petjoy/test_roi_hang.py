from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()
    for ma in ["PJ-111", "PJ-222", "PJ-333"]:
        q.enqueue(ma)
    assert q.roi_hang("PJ-333") is True
    assert q.to_list() == ["PJ-111", "PJ-222"]
    assert q.tail.value == "PJ-222"         # tail phải lùi về thú cưng liền trước
    q.enqueue("PJ-444")
    assert q.to_list() == ["PJ-111", "PJ-222", "PJ-444"]
    assert q.size() == 3


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()
    q.enqueue("PJ-111")
    q.enqueue("PJ-222")
    assert q.roi_hang("PJ-111") is True
    assert q.head.value == "PJ-222"         # head phải tiến lên
    assert q.size() == 1
    assert q.dequeue() == "PJ-222"
    assert q.is_empty()
