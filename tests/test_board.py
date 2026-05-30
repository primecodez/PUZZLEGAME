import types

from jigsaw_project.src.board import Board


class DummyPiece:
    def __init__(self, current_pos, correct_pos):
        self.current_pos = current_pos
        self.correct_pos = correct_pos

    def snap_to_grid(self):
        # no-op for tests
        pass


def test_swap_pieces_immediate():
    board = Board(rows=2, cols=2)
    board.tile_size = (100, 100)

    a = DummyPiece((0, 0), (0, 0))
    b = DummyPiece((0, 1), (0, 1))
    board.pieces = [a, b]

    board.swap_pieces_with_option(a, b, animate=False)
    assert a.current_pos == (0, 1)
    assert b.current_pos == (0, 0)


def test_check_win_true_false():
    board = Board(rows=2, cols=2)
    p1 = DummyPiece((0, 0), (0, 0))
    p2 = DummyPiece((0, 1), (0, 1))
    p3 = DummyPiece((1, 0), (1, 0))
    p4 = DummyPiece((1, 1), (1, 1))
    board.pieces = [p1, p2, p3, p4]
    assert board.check_win() is True

    p4.current_pos = (0, 0)
    assert board.check_win() is False
