"""Tests for Sudoku config constants."""

from src.config import (
    BOX_SIZE,
    DIFFICULTY_REMOVE_COUNT,
    DIFFICULTY_VALUES,
    GRID_SIZE,
    MAX_DIFFICULTY,
)


def test_grid_size():
    """GRID_SIZE is 9."""
    assert GRID_SIZE == 9


def test_box_size():
    """BOX_SIZE is 3."""
    assert BOX_SIZE == 3


def test_max_difficulty():
    """MAX_DIFFICULTY is 4."""
    assert MAX_DIFFICULTY == 4


def test_difficulty_values():
    """DIFFICULTY_VALUES maps 1-4 to names."""
    assert DIFFICULTY_VALUES[1] == "Easy"
    assert DIFFICULTY_VALUES[2] == "Medium"
    assert DIFFICULTY_VALUES[3] == "Hard"
    assert DIFFICULTY_VALUES[4] == "Expert"


def test_difficulty_remove_count():
    """DIFFICULTY_REMOVE_COUNT specifies cells to remove."""
    assert DIFFICULTY_REMOVE_COUNT[1] == 30
    assert DIFFICULTY_REMOVE_COUNT[2] == 40
    assert DIFFICULTY_REMOVE_COUNT[3] == 50
    assert DIFFICULTY_REMOVE_COUNT[4] == 60
