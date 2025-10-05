from typing import Optional, Iterator, List, Tuple
from .board import Board, EMPTY, X, O


def lines(board: Board) -> Iterator[list[tuple[int, int]]]:
    """Yield all potential winning lines: rows, columns, and both diagonals."""
    n = len(board)

    # Rows
    for r in range(n):
        yield [(r, c) for c in range(n)]
    # Columns
    for c in range(n):
        yield [(r, c) for r in range(n)]
    # Main diagonal
    yield [(i, i) for i in range(n)]
    # Anti-diagonal
    yield [(i, n - 1 - i) for i in range(n)]


def check_winner(board: Board) -> Optional[str]:
    """Return 'X' or 'O' if someone won, else None."""
    for line in lines(board):
        vals = [board[r][c] for r, c in line]
        if vals[0] != EMPTY and all(v == vals[0] for v in vals):
            return vals[0]
    return None


def board_full(board: Board) -> bool:
    """Return True if there are no EMPTY cells on the board."""
    return all(cell != EMPTY for row in board for cell in row)


def tie(board: Board) -> bool:
    """True if board is full and there is no winner."""
    return check_winner(board) is None and board_full(board)


def next_player(mark: str) -> str:
    """Return the other player's mark."""
    return O if mark == X else X
