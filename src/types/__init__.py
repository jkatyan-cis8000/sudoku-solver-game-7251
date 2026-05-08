"""Type definitions for Sudoku game."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import NewType

Grid = NewType("Grid", list[list[int | None]])
Cell = tuple[int, int]


class Difficulty(Enum):
    """Difficulty levels for Sudoku puzzles."""

    EASY = 1
    MEDIUM = 2
    HARD = 3
    EXPERT = 4


@dataclass(frozen=True)
class CellState:
    """State of a single cell."""

    row: int
    col: int
    value: int | None
    fixed: bool


@dataclass(frozen=True)
class GameState:
    """Complete game state."""

    grid: Grid
    initial_grid: Grid
    difficulty: Difficulty
    mistakes: int
    max_mistakes: int
    started: bool
    completed: bool


@dataclass(frozen=True)
class Puzzle:
    """A Sudoku puzzle with solution."""

    grid: Grid
    solution: Grid
    difficulty: Difficulty
