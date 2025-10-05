from typing import Optional
from .board import Board


def safe_int_input(prompt: str) -> Optional[int]:
    """
    Safely read an integer from input.
    - Blank/Enter → None
    - Non-numeric → None
    """
    s = input(prompt).strip()
    if s == "":
        return None
    if not s.lstrip("-").isdigit():
        return None
    try:
        return int(s)
    except ValueError:
        return None


def print_board(board: Board) -> None:
    """Pretty-print the board."""
    n = len(board)
    print("\n   " + " ".join(str(c) for c in range(n)))
    for r in range(n):
        print(f"{r}  " + " ".join(board[r]))
    print()


def choose_mode() -> str:
    """
    Choose game mode:
    - 'PP' → Human vs Human
    - 'PC' → Human vs CPU
    - 'CC' → CPU vs CPU
    """
    print("Select game mode:")
    print("1) Human vs Human")
    print("2) Human vs CPU")
    print("3) CPU vs CPU (simulation)")
    while True:
        opt = input("Enter 1/2/3: ").strip()
        if opt == "1":
            return "PP"
        if opt == "2":
            return "PC"
        if opt == "3":
            return "CC"
        print("Invalid choice. Try again.")


def choose_board_size() -> int:
    """Choose board size: 3 or 4."""
    print("Board size:")
    print("1) 3x3 (classic)")
    print("2) 4x4 (challenge)")
    while True:
        opt = input("Enter 1/2: ").strip()
        if opt == "1":
            return 3
        if opt == "2":
            return 4
        print("Invalid choice. Try again.")
