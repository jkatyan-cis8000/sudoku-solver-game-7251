"""Repository layer for Sudoku game.

This module provides data access abstractions.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from src.types import Difficulty, Puzzle


class Repo(ABC):
    """Abstract repository interface for puzzle persistence."""

    @abstractmethod
    def save_puzzle(self, puzzle: Puzzle) -> None:
        """Save a puzzle to persistent storage."""

    @abstractmethod
    def load_puzzle(self, difficulty: Difficulty, index: int = 0) -> Puzzle | None:
        """Load a puzzle by difficulty level."""

    @abstractmethod
    def generate_puzzle(self, difficulty: Difficulty) -> Puzzle:
        """Generate a new puzzle."""

    def list_puzzles(self, difficulty: Difficulty | None = None) -> list[str]:
        """List available puzzles, optionally filtered by difficulty."""
        return []

    def clear(self, path: Path) -> None:
        """Clear all stored puzzles."""
        pass
