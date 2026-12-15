# Chess Moves

This is a Python project that calculates the possible moves for chess pieces on an 8x8 board.

## Current Features
*   **Queen (`src/queen.py`):** Marks the Queen (`Q`) and all attacked squares (`*`).
*   **Knight (`src/knight.py`):** Marks the Knight (`N`) and all attacked squares (`*`).
*   **Bishop (`src/bishop.py`):** Marks the Bishop (`B`) and all attacked squares (`*`).
*   **Rook (`src/rook.py`):** Marks the Rook (`R`) and all attacked squares (`*`).

All scripts use standard chess notation (e.g., `e4`), where:
*   `Q`, `N`, `B`, `R` — the piece's position.
*   `*` — squares the piece attacks.
*   `.` — empty squares.

## How to Run
1. Clone the repository.
2. Run the script for the desired piece:
   ```bash
   python src/queen.py
