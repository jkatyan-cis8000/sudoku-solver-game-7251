"""Game logic and state management for Sudoku."""

from __future__ import annotations

from src.config import MISTAKE_LIMIT
from src.types import Difficulty, GameState, Grid


class Game:
    """Manages the game state and game flow."""

    def __init__(self, difficulty: Difficulty = Difficulty.EASY):
        """Initialize a new game with the given difficulty."""
        self.difficulty = difficulty
        self.grid: Grid = Grid([[None for _ in range(9)] for _ in range(9)])
        self.initial_grid: Grid = Grid([[None for _ in range(9)] for _ in range(9)])
        self.mistakes = 0
        self.max_mistakes = MISTAKE_LIMIT
        self.started = False
        self.completed = False

    def start(self, puzzle: Grid) -> None:
        """Start the game with the given puzzle."""
        self.grid = Grid([row[:] for row in puzzle])
        self.initial_grid = Grid([row[:] for row in puzzle])
        self.started = True
        self.completed = False
        self.mistakes = 0

    def make_move(self, row: int, col: int, value: int) -> tuple[bool, str]:
        """
        Make a move at the given position with the given value.
        
        Returns (success, message).
        """
        if not self.started:
            return (False, "Game not started")
        
        if self.completed:
            return (False, "Game already completed")
        
        if self.initial_grid[row][col] is not None:
            return (False, "Cannot modify fixed cell")
        
        if value < 1 or value > 9:
            return (False, "Value must be between 1 and 9")
        
        if not self._is_valid_move(row, col, value):
            self.mistakes += 1
            if self.mistakes >= self.max_mistakes:
                self.completed = True
                return (False, f"Game over! Too many mistakes ({self.max_mistakes}).")
            return (False, f"Invalid move. Mistakes: {self.mistakes}/{self.max_mistakes}")
        
        self.grid[row][col] = value
        
        if self._is_complete():
            self.completed = True
            return (True, "Congratulations! Puzzle solved!")
        
        return (True, "Move accepted")

    def _is_valid_move(self, row: int, col: int, value: int) -> bool:
        """Check if a move is valid."""
        # Check row
        for c in range(9):
            if c != col and self.grid[row][c] == value:
                return False
        
        # Check column
        for r in range(9):
            if r != row and self.grid[r][col] == value:
                return False
        
        # Check 3x3 box
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if (r != row or c != col) and self.grid[r][c] == value:
                    return False
        
        return True

    def _is_complete(self) -> bool:
        """Check if the grid is completely filled and valid."""
        # Check if grid is full
        for r in range(9):
            for c in range(9):
                if self.grid[r][c] is None:
                    return False
        
        # Check if valid solution
        for r in range(9):
            for c in range(9):
                val = self.grid[r][c]
                self.grid[r][c] = None
                if not self._is_valid_move(r, c, val):
                    self.grid[r][c] = val
                    return False
                self.grid[r][c] = val
        
        return True

    def get_state(self) -> GameState:
        """Get the current game state."""
        return GameState(
            grid=self.grid,
            initial_grid=self.initial_grid,
            difficulty=self.difficulty,
            mistakes=self.mistakes,
            max_mistakes=self.max_mistakes,
            started=self.started,
            completed=self.completed,
        )

    def get_hint(self) -> tuple[int, int, int] | None:
        """Get a hint for an empty cell."""
        for r in range(9):
            for c in range(9):
                if self.grid[r][c] is None:
                    # Return a valid value for this cell
                    for val in range(1, 10):
                        if self._is_valid_move(r, c, val):
                            return (r, c, val)
        return None

    def reset(self) -> None:
        """Reset the game to initial state."""
        self.grid = Grid([row[:] for row in self.initial_grid])
        self.mistakes = 0
        self.completed = False
