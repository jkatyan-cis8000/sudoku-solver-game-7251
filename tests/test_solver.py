"""Tests for Sudoku solver."""

import pytest

from src.service import solver
from src.types import Grid


class TestSolveSudoku:
    """Tests for solve_sudoku function."""

    def test_solve_empty_grid(self):
        """Empty grid is solved correctly."""
        grid = Grid([[None for _ in range(9)] for _ in range(9)])
        solution = solver.solve_sudoku(grid)
        assert solution is not None
        assert solver.is_complete(solution)

    def test_solve_partial_grid(self):
        """Partially filled grid can be solved."""
        grid = Grid([
            [5, 3, None, None, 7, None, None, None, None],
            [6, None, None, 1, 9, 5, None, None, None],
            [None, 9, 8, None, None, None, None, 6, None],
            [8, None, None, None, 6, None, None, None, 3],
            [4, None, None, 8, None, 3, None, None, 1],
            [7, None, None, None, 2, None, None, None, 6],
            [None, 6, None, None, None, None, 2, 8, None],
            [None, None, None, 4, 1, 9, None, None, 5],
            [None, None, None, None, 8, None, None, 7, 9],
        ])
        solution = solver.solve_sudoku(grid)
        assert solution is not None
        assert solver.is_complete(solution)

    def test_invalid_grid_returns_none(self):
        """Grid with conflicting values returns None."""
        grid = Grid([
            [5, 5, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
            [None, None, None, None, None, None, None, None, None],
        ])
        solution = solver.solve_sudoku(grid)
        assert solution is None

    def test_is_complete_with_complete_grid(self):
        """is_complete returns True for valid complete grid."""
        grid = Grid([
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9],
        ])
        assert solver.is_complete(grid) is True

    def test_is_complete_with_incomplete_grid(self):
        """is_complete returns False for incomplete grid."""
        grid = Grid([[None for _ in range(9)] for _ in range(9)])
        assert solver.is_complete(grid) is False


class TestIsValid:
    """Tests for _is_valid helper."""

    def test_valid_placement(self):
        """Valid placement returns True."""
        grid = Grid([[None for _ in range(9)] for _ in range(9)])
        assert solver._is_valid(grid, 0, 0, 5) is True

    def test_invalid_row(self):
        """Placement with duplicate in row returns False."""
        grid = Grid([[5] + [None] * 8] + [[None] * 9 for _ in range(8)])
        assert solver._is_valid(grid, 1, 0, 5) is False

    def test_invalid_col(self):
        """Placement with duplicate in column returns False."""
        grid = Grid([[5] + [None] * 8 for _ in range(9)])
        assert solver._is_valid(grid, 0, 1, 5) is False

    def test_invalid_box(self):
        """Placement with duplicate in 3x3 box returns False."""
        grid = Grid([[5] + [None] * 8 for _ in range(9)])
        assert solver._is_valid(grid, 1, 1, 5) is False


class TestFindEmpty:
    """Tests for _find_empty helper."""

    def test_find_empty_cell(self):
        """Finds first empty cell."""
        grid = Grid([[1, None], [None, 4]])
        result = solver._find_empty(grid)
        assert result == (0, 1)

    def test_no_empty_cell(self):
        """Returns None if no empty cell."""
        grid = Grid([[1, 2], [3, 4]])
        result = solver._find_empty(grid)
        assert result is None
