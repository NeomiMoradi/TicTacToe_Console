from game.board import create_board, place_mark, is_empty, X, O, Board
from game.rules import check_winner, tie, next_player
from game.io_cli import safe_int_input, print_board, choose_mode, choose_board_size
from ai.smart_cpu import get_cpu_move, find_winning_move


def get_human_move(board: Board, mark: str) -> tuple[int, int]:
    """Read a legal human move with validations (numbers, range, empty cell)."""
    n = len(board)
    while True:
        print(f"Player '{mark}' turn. Pick a cell: row then column (0–{n-1}).")
        r = safe_int_input("Row: ")
        c = safe_int_input("Col: ")
        if r is None or c is None:
            print("Invalid input: numbers only (no blanks). Try again.\n")
            continue
        if not (0 <= r < n and 0 <= c < n):
            print(f"Out of range: values must be between 0 and {n-1}. Try again.\n")
            continue
        if not is_empty(board, r, c):
            print("Cell is taken. Choose an empty one.\n")
            continue
        return r, c


def ask_yes_no(prompt: str, default_yes: bool = True) -> bool:
    """Generic yes/no question with default."""
    suffix = "[Y/n]" if default_yes else "[y/N]"
    ans = input(f"{prompt} {suffix} ").strip().lower()
    if ans == "" and default_yes:
        return True
    if ans == "":
        return False
    return ans in ("y", "yes", "true")


def game_loop() -> None:
    """Main game loop with replay."""
    print("\n— Tic-Tac-Toe —\n")
    mode = choose_mode()      # 'PP' / 'PC' / 'CC'
    n = choose_board_size()   # 3 or 4
    board = create_board(n)
    current = X               # X always starts
    print_board(board)

    # Decide which sides are human-controlled
    human_for = {X, O} if mode == "PP" else ({X} if mode == "PC" else set())

    while True:
        # Hint: immediate winning move, if any
        hint = find_winning_move(board, current)
        if hint:
            hr, hc = hint
            print(f"Hint: {current} can win now at: ({hr}, {hc})")

        # Get move
        if current in human_for:
            r, c = get_human_move(board, current)
        else:
            r, c = get_cpu_move(board, current)  # Smart CPU (win > block > random)

        place_mark(board, r, c, current)
        print_board(board)

        winner = check_winner(board)
        if winner:
            print(f"🎉 Winner: '{winner}'")
            if ask_yes_no("Start a new game?", default_yes=True):
                return game_loop()
            else:
                print("Thanks for playing. Bye!")
                return

        if tie(board):
            print("🔷 Draw! Board is full and there is no winner.")
            if ask_yes_no("Start a new game?", default_yes=True):
                return game_loop()
            else:
                print("Thanks for playing. Bye!")
                return

        current = next_player(current)  # Next turn


if __name__ == "__main__":
    game_loop()
