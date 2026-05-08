"""Sudoku puzzle solver using backtracking algorithm."""

from __future__ import annotations

from src.types import Grid


def solve_sudoku(grid: Grid) -> Grid | None:
    """
    Solve a Sudoku puzzle using backtracking.

    Returns the solved grid or None if no solution exists.
    """
    grid_copy = [row[:] for row in grid]

    def backtrack() -> bool:
        """Recursively solve the puzzle using backtracking."""
        empty_cell = _find_empty(grid_copy)
        if empty_cell is None:
            return True

        row, col = empty_cell

        for num in range(1, 10):
            if _is_valid_placement(grid_copy, row, col, num):
                grid_copy[row][col] = num

                if backtrack():
                    return True

                grid_copy[row][col] = None

        return False

    if backtrack():
        return Grid(grid_copy)
    return None


def _find_empty(grid: Grid) -> tuple[int, int] | None:
    """Find the first empty cell (value None)."""
    for r in range(9):
        for c in range(9):
            if grid[r][c] is None:
                return (r, c)
    return None


def _is_valid_placement(grid: Grid, row: int, col: int, value: int) -> bool:
    """Check if placing value at (row, col) is valid according to Sudoku rules."""
    # Check row
    for c in range(9):
        if c != col and grid[row][c] == value:
            return False

    # Check column
    for r in range(9):
        if r != row and grid[r][col] == value:
            return False

    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if (r != row or c != col) and grid[r][c] == value:
                return False

    return True
