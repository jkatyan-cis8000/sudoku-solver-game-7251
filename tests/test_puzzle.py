"""Tests for Sudoku puzzle generation."""

from src.service import puzzle
from src.types import Difficulty, Grid


class TestGenerateSudoku:
    """Tests for generate_sudoku function."""

    def test_generate_easy_puzzle(self):
        """Generates easy puzzle with correct difficulty."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.EASY)
        assert puzzle_obj.difficulty == Difficulty.EASY
        assert len(puzzle_obj.grid) == 9
        assert len(puzzle_obj.solution) == 9
        assert len(puzzle_obj.grid[0]) == 9

    def test_generate_medium_puzzle(self):
        """Generates medium puzzle."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.MEDIUM)
        assert puzzle_obj.difficulty == Difficulty.MEDIUM

    def test_generate_hard_puzzle(self):
        """Generates hard puzzle."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.HARD)
        assert puzzle_obj.difficulty == Difficulty.HARD

    def test_generate_expert_puzzle(self):
        """Generates expert puzzle."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.EXPERT)
        assert puzzle_obj.difficulty == Difficulty.EXPERT

    def test_solution_is_valid(self):
        """Solution is a valid complete grid."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.EASY)
        assert puzzle_obj.solution is not None
        from src.service import solver
        assert solver.is_complete(puzzle_obj.solution)

    def test_puzzle_has_empty_cells(self):
        """Puzzle has some empty cells."""
        puzzle_obj = puzzle.generate_sudoku(Difficulty.EASY)
        empty_count = sum(1 for row in puzzle_obj.grid for cell in row if cell is None)
        assert empty_count > 0
