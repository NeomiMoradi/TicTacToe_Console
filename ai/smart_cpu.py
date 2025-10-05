import random
from typing import Tuple, Optional
from game.board import Board, EMPTY, X, O
from game.rules import check_winner


def simulate_move(board: Board, r: int, c: int, mark: str) -> bool:
    """Return True if placing 'mark' at (r,c) would immediately win."""
    if board[r][c] != EMPTY:
        return False
    board[r][c] = mark
    won = (check_winner(board) == mark)
    board[r][c] = EMPTY
    return won


def find_winning_move(board: Board, mark: str) -> Optional[Tuple[int, int]]:
    """Find an immediate winning move for 'mark', if any."""
    n = len(board)
    for r in range(n):
        for c in range(n):
            if board[r][c] == EMPTY and simulate_move(board, r, c, mark):
                return (r, c)
    return None


def get_cpu_move(board: Board, mark: str) -> Tuple[int, int]:
    """CPU with basic strategy: win > block > random."""
    opponent = O if mark == X else X

    # 1) Try to win now
    win = find_winning_move(board, mark)
    if win:
        return win

    # 2) Otherwise, block opponent's immediate win
    block = find_winning_move(board, opponent)
    if block:
        return block

    # 3) Otherwise, play randomly
    empties = [(r, c) for r, row in enumerate(board) for c, v in enumerate(row) if v == EMPTY]
    return random.choice(empties)
