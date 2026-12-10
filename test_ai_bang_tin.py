"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


# Phần C: kiểm thử bổ sung các trường hợp biên.
def assert_board(board, expected):
    assert board.to_text() == " -> ".join(expected + ["None"])
    assert board.size == len(expected)
    if expected:
        assert board.head.value == expected[0]
        assert board.tail.value == expected[-1]
        current = board.head
        while current.next is not None:
            current = current.next
        assert board.tail is current
        assert board.tail.next is None
    else:
        assert board.head is None
        assert board.tail is None


def test_em_remove_empty():
    board = chain([])
    assert remove_all(board, "KT1") == 0
    assert_board(board, [])


def test_em_remove_head():
    board = chain(["KT1", "KT1", "TB101"])
    assert remove_all(board, "KT1") == 2
    assert_board(board, ["TB101"])


def test_em_remove_tail():
    board = chain(["TB101", "KT1"])
    assert remove_all(board, "KT1") == 1
    assert_board(board, ["TB101"])


def test_em_remove_consecutive():
    board = chain(["TB101", "KT1", "KT1", "TB102"])
    assert remove_all(board, "KT1") == 2
    assert_board(board, ["TB101", "TB102"])


def test_em_remove_all_matching():
    board = chain(["KT1", "KT1", "KT1"])
    assert remove_all(board, "KT1") == 3
    assert_board(board, [])


def test_em_count_empty():
    assert count_with_prefix(chain([]), "KT") == 0


def test_em_count_head_tail():
    board = chain(["KT1", "TB101", "KT2"])
    assert count_with_prefix(board, "KT") == 2
    assert_board(board, ["KT1", "TB101", "KT2"])


def test_em_count_consecutive_all():
    board = chain(["KT1", "KT2", "KT3"])
    assert count_with_prefix(board, "KT") == 3
    assert count_with_prefix(board, "TB") == 0
    assert count_with_prefix(board, "") == 3
    assert_board(board, ["KT1", "KT2", "KT3"])


def test_em_oldest_empty():
    assert oldest(chain([])) is None


def test_em_oldest_single():
    board = chain(["TB101"])
    assert oldest(board) == "TB101"
    assert_board(board, ["TB101"])
