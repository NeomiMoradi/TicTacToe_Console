# Tic-Tac-Toe (Console Version, Python)

A clean, modular **Tic-Tac-Toe** implementation for the console — written in Python 3.  
Includes both **human** and **CPU** play modes, modular design, and intelligent move logic.

---

## Features

- **3 Game Modes**:
  - Human vs Human
  - Human vs CPU
  - CPU vs CPU (auto-simulation)
- **Dynamic Board Sizes**: 3×3 (classic) or 4×4 (challenge mode)
- **Smart CPU**: detects and plays winning/blocking moves (`win > block > random`)
- **Hint System**: shows if the next move could win the game
- **Robust Input Validation**: numbers only, range-checked, and no overwriting cells
- **Replay Option**: prompt to start a new game at the end of each round
- **Clear, modular architecture** for testing and further extension

---

## Project Structure

```
tictactoe/
├─ app.py                     # Main game loop and orchestration
├─ game/
│  ├─ __init__.py
│  ├─ board.py                # Board creation and manipulation
│  ├─ rules.py                # Game logic: win/tie detection, turn switching
│  └─ io_cli.py               # Console I/O (input validation, printing, menus)
├─ ai/
│  ├─ __init__.py
└─ └─ smart_cpu.py            # Smart CPU logic: win/block/random move logic

---


### Run the game
```bash
cd tictactoe
python app.py
```

### Choose your game mode
Follow the console instructions to pick:
- Game type (Human vs Human, Human vs CPU, CPU vs CPU)
- Board size (3×3 or 4×4)

### Enjoy the match!
Use keyboard input for row/column numbers (0–2 or 0–3).

---

##  AI Logic Summary

The **Smart CPU** uses a simple but effective three-step logic:

1. **Try to win**: If there's a move that immediately wins — play it.  
2. **Block the opponent**: If the other player could win next — block them.  
3. **Otherwise**: pick a random empty cell.



## Future Extensions

- Add **difficulty levels** (Random / Smart / Minimax unbeatable AI)
- Add **GUI interface** using Tkinter or PyQt
- Add **score tracking** between rounds


**Author:** Naomi Moradi  
**Version:** 1.1 (Refactored modular version)  
**License:** MIT  
