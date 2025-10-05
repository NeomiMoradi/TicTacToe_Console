from typing import List

EMPTY = "_"
X = "X"
O = "O"

Board = List[List[str]]


def create_board(n: int = 3) -> Board:
    """Create an empty n×n board."""
    return [[EMPTY for _ in range(n)] for _ in range(n)]


def is_empty(board: Board, r: int, c: int) -> bool:
    """Return True if the cell at (r, c) is EMPTY."""
    return board[r][c] == EMPTY


def place_mark(board: Board, r: int, c: int, mark: str) -> None:
    """Place 'mark' into cell (r, c). Assumes the move is legal."""
    board[r][c] = mark
