"""Tests for Sudoku types."""

import pytest

from src.types import Cell, Difficulty, Grid, GameState, Puzzle


class TestDifficulty:
    """Tests for Difficulty enum."""

    def test_difficulty_levels(self):
        """All difficulty levels exist."""
        assert Difficulty.EASY.value == 1
        assert Difficulty.MEDIUM.value == 2
        assert Difficulty.HARD.value == 3
        assert Difficulty.EXPERT.value == 4


class TestPuzzle:
    """Tests for Puzzle dataclass."""

    def test_puzzle_creation(self):
        """Puzzle can be created with grid and solution."""
        grid = Grid([[1, 2], [3, 4]])
        solution = Grid([[1, 2], [3, 4]])
        puzzle = Puzzle(grid=grid, solution=solution, difficulty=Difficulty.EASY)
        assert puzzle.grid == grid
        assert puzzle.solution == solution
        assert puzzle.difficulty == Difficulty.EASY


class TestGameState:
    """Tests for GameState dataclass."""

    def test_game_state_creation(self):
        """GameState can be created with all fields."""
        grid = Grid([[1, None], [None, 4]])
        initial = Grid([[1, None], [None, 4]])
        state = GameState(
            grid=grid,
            initial_grid=initial,
            difficulty=Difficulty.MEDIUM,
            mistakes=0,
            max_mistakes=3,
            started=True,
            completed=False,
        )
        assert state.grid == grid
        assert state.initial_grid == initial
        assert state.difficulty == Difficulty.MEDIUM
        assert state.mistakes == 0
        assert state.max_mistakes == 3
        assert state.started is True
        assert state.completed is False


class TestCellState:
    """Tests for CellState dataclass."""

    def test_cell_state_creation(self):
        """CellState can be created."""
        cell = Cell(row=0, col=0, value=5, fixed=True)
        assert cell.row == 0
        assert cell.col == 0
        assert cell.value == 5
        assert cell.fixed is True


class TestGridType:
    """Tests for Grid type."""

    def test_grid_is_list_of_lists(self):
        """Grid is a list of lists with int or None values."""
        grid: Grid = Grid([[1, None], [None, 4]])
        assert len(grid) == 2
        assert len(grid[0]) == 2
        assert grid[0][0] == 1
        assert grid[0][1] is None
