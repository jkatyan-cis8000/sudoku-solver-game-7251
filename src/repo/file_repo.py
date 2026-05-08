"""File-based repository for Sudoku puzzles."""

from __future__ import annotations

import json
from pathlib import Path

from src.config import DIFFICULTY_REMOVE_COUNT
from src.repo import Repo
from src.types import Difficulty, Grid, Puzzle


class FileRepo(Repo):
    """File-based repository for storing and loading Sudoku puzzles."""

    def __init__(self, base_path: Path | None = None):
        """Initialize file repository."""
        self.base_path = base_path or Path(__file__).parent / "puzzles"
        self.base_path.mkdir(exist_ok=True)

    def save_puzzle(self, puzzle: Puzzle) -> None:
        """Save a puzzle to file."""
        data = {
            "grid": [[c if c is not None else 0 for c in row] for row in puzzle.grid],
            "solution": [[c if c is not None else 0 for c in row] for row in puzzle.solution],
            "difficulty": puzzle.difficulty.name,
        }
        filename = f"puzzle_{puzzle.difficulty.name}_{len(puzzle.grid)}.json"
        filepath = self.base_path / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def load_puzzle(self, difficulty: Difficulty, index: int = 0) -> Puzzle | None:
        """Load a puzzle by difficulty."""
        files = list(self.base_path.glob(f"puzzle_{difficulty.name}_*.json"))
        if not files:
            return None
        filepath = files[index % len(files)]
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        grid = [[c if c != 0 else None for c in row] for row in data["grid"]]
        solution = [[c if c != 0 else None for c in row] for row in data["solution"]]
        return Puzzle(grid=Grid(grid), solution=Grid(solution), difficulty=difficulty)

    def generate_puzzle(self, difficulty: Difficulty) -> Puzzle:
        """Generate a new puzzle (delegated to puzzle service)."""
        raise NotImplementedError("Use PuzzleService.generate_puzzle() instead")
