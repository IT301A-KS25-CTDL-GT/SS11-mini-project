"""FR-04: kiểm thử thư viện và lịch sạc, tập trung vào trường hợp biên."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def tao_hang(*gia_tri):
    hang = LinkedQueue()
    for x in gia_tri:
        hang.enqueue(x)
    return hang


def test_queue_rong_bao_loi():
    hang = LinkedQueue()
    assert hang.size() == 0
    try:
        hang.dequeue()
        assert False, "phải báo IndexError"
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"


def test_queue_lay_het_roi_them_lai():
    hang = tao_hang("A", "B")
    assert hang.dequeue() == "A"      # đúng thứ tự vào trước ra trước
    assert hang.dequeue() == "B"
    assert hang.head is None and hang.tail is None
    hang.enqueue("C")
    assert hang.to_list() == ["C"] and hang.size() == 1


def test_queue_roi_hang_moi_vi_tri():
    hang = tao_hang("A", "B", "C", "D")
    assert hang.roi_hang("A") is True             # đầu
    assert hang.roi_hang("C") is True             # giữa
    assert hang.roi_hang("D") is True             # cuối
    assert hang.tail.value == "B"
    hang.enqueue("E")                             # tail sai sẽ lộ ở đây
    assert hang.to_list() == ["B", "E"] and hang.size() == 2
    assert hang.roi_hang("X") is False and hang.size() == 2


def test_queue_roi_hang_duy_nhat_va_trung():
    hang = tao_hang("A")
    assert hang.roi_hang("A") is True
    assert hang.head is None and hang.tail is None and hang.size() == 0
    hang = tao_hang("A", "B", "A")
    hang.roi_hang("A")                            # chỉ bỏ nút đầu tiên
    assert hang.to_list() == ["B", "A"]


def test_stack_thu_tu_va_bien():
    ngan = LinkedStack()
    ngan.push(1)
    ngan.push(2)
    assert ngan.peek() == 2 and ngan.size() == 2  # peek không lấy ra
    assert ngan.pop() == 2
    assert ngan.pop() == 1
    for ham in (ngan.pop, ngan.peek):
        try:
            ham()
            assert False, "phải báo IndexError"
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    ngan.push(3)
    ngan.clear()
    assert ngan.is_empty() and ngan.size() == 0


def test_lich_trung_va_thao_tac_loi():
    lich = LichSac()
    assert lich.hoan_tac() is None and lich.lam_lai() is None
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()                               # B chờ làm lại
    try:
        lich.dat_lich("A")
        assert False, "phải báo ValueError"
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    assert lich.huy_lich("X") is False
    assert lich.lam_lai() == "B"                  # thao tác lỗi không xoá redo
    assert lich.ds_lich == ["A", "B"]


def test_lich_hoan_tac_huy_dung_vi_tri():
    lich = LichSac()
    for bien_so in ("A", "B", "C"):
        lich.dat_lich(bien_so)
    assert lich.huy_lich("B") is True
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"                 # làm lại xong vẫn hoàn tác được
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    for thao_tac_moi in ("dat", "huy"):
        lich = LichSac()
        lich.dat_lich("A")
        lich.dat_lich("B")
        lich.hoan_tac()
        if thao_tac_moi == "dat":
            lich.dat_lich("C")
        else:
            lich.huy_lich("A")
        assert lich.lam_lai() is None
