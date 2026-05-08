"""Sudoku puzzle generator."""

from __future__ import annotations

import random

from src.config import DIFFICULTY_REMOVE_COUNT, GRID_SIZE, MAX_DIFFICULTY
from src.service.solver import solve_sudoku
from src.types import Difficulty, Grid, Puzzle


def generate_full_sudoku() -> Grid:
    """
    Generate a complete valid Sudoku grid.

    This creates a valid solution grid from scratch.
    """
    grid: Grid = Grid([[None for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)])

    _fill_grid(grid)
    return grid


def _fill_grid(grid: Grid) -> bool:
    """Fill the grid using backtracking with randomization."""
    empty = _find_empty(grid)
    if empty is None:
        return True

    row, col = empty

    numbers = list(range(1, 10))
    random.shuffle(numbers)

    for num in numbers:
        if _is_valid(grid, row, col, num):
            grid[row][col] = num

            if _fill_grid(grid):
                return True

            grid[row][col] = None

    return False


def _find_empty(grid: Grid) -> tuple[int, int] | None:
    """Find the first empty cell."""
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if grid[r][c] is None:
                return (r, c)
    return None


def _is_valid(grid: Grid, row: int, col: int, value: int) -> bool:
    """Check if placing value at (row, col) is valid."""
    # Check row
    for c in range(GRID_SIZE):
        if grid[row][c] == value:
            return False

    # Check column
    for r in range(GRID_SIZE):
        if grid[r][col] == value:
            return False

    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == value:
                return False

    return True


def generate_puzzle(difficulty: Difficulty) -> Puzzle:
    """
    Generate a new Sudoku puzzle with the specified difficulty.

    Returns a Puzzle containing the puzzle grid and its solution.
    """
    # Generate a full valid solution
    solution = generate_full_sudoku()

    # Convert to list for mutation
    puzzle_grid = [row[:] for row in solution]

    # Determine how many cells to remove based on difficulty
    remove_count = DIFFICULTY_REMOVE_COUNT.get(difficulty.value, 30)

    # Remove cells while ensuring unique solution
    removed = 0
    attempts = 0
    max_attempts = remove_count * 10

    while removed < remove_count and attempts < max_attempts:
        attempts += 1
        row = random.randint(0, 8)
        col = random.randint(0, 8)

        if puzzle_grid[row][col] is None:
            continue

        original_value = puzzle_grid[row][col]
        puzzle_grid[row][col] = None

        # Check if puzzle still has unique solution
        solutions = _count_solutions(puzzle_grid, 2)
        if solutions != 1:
            # Put it back - this removal makes it ambiguous
            puzzle_grid[row][col] = original_value
        else:
            removed += 1

    return Puzzle(
        grid=Grid(puzzle_grid),
        solution=Grid(solution),
        difficulty=difficulty,
    )


def _count_solutions(grid: list[list[int | None]], max_solutions: int) -> int:
    """Count the number of solutions, stopping at max_solutions."""
    grid_copy = [row[:] for row in grid]

    def count() -> int:
        """Recursively count solutions."""
        empty = _find_empty_in_list(grid_copy)
        if empty is None:
            return 1

        row, col = empty
        solutions = 0

        for num in range(1, 10):
            if _is_valid_in_list(grid_copy, row, col, num):
                grid_copy[row][col] = num
                solutions += count()
                grid_copy[row][col] = None

                if solutions >= max_solutions:
                    return solutions

        return solutions

    return count()


def _find_empty_in_list(grid: list[list[int | None]]) -> tuple[int, int] | None:
    """Find the first empty cell in a list-based grid."""
    for r in range(9):
        for c in range(9):
            if grid[r][c] is None:
                return (r, c)
    return None


def _is_valid_in_list(grid: list[list[int | None]], row: int, col: int, value: int) -> bool:
    """Check if placing value in a list-based grid is valid."""
    for c in range(9):
        if grid[row][c] == value:
            return False
    for r in range(9):
        if grid[r][col] == value:
            return False
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == value:
                return False
    return True
