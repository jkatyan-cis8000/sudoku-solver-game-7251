"""File-based persistence for Sudoku puzzles."""

from __future__ import annotations

import json
from pathlib import Path

from src.types import Difficulty, Grid, Puzzle


class PuzzleRepo:
    """Repository for persisting and loading Sudoku puzzles."""

    def __init__(self, storage_path: Path):
        self.storage_path = storage_path
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def save_puzzle(self, puzzle: Puzzle) -> None:
        """Save a puzzle to file."""
        data = {
            "grid": self._grid_to_list(puzzle.grid),
            "solution": self._grid_to_list(puzzle.solution),
            "difficulty": puzzle.difficulty.name,
        }
        filename = f"puzzle_{puzzle.difficulty.name}_{id(puzzle)}.json"
        filepath = self.storage_path / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def load_puzzle(self, filename: str) -> Puzzle | None:
        """Load a puzzle from file."""
        filepath = self.storage_path / filename
        if not filepath.exists():
            return None
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Puzzle(
            grid=self._list_to_grid(data["grid"]),
            solution=self._list_to_grid(data["solution"]),
            difficulty=Difficulty[data["difficulty"]],
        )

    def get_all_puzzles(self) -> list[Path]:
        """Get list of all stored puzzle files."""
        return list(self.storage_path.glob("puzzle_*.json"))

    def _grid_to_list(self, grid: Grid) -> list[list[int | None]]:
        """Convert Grid to list for JSON serialization."""
        result = []
        for row in grid:
            result_row = []
            for cell in row:
                result_row.append(cell)
            result.append(result_row)
        return result

    def _list_to_grid(self, data: list[list[int | None]]) -> Grid:
        """Convert list from JSON to Grid."""
        return Grid(data)
