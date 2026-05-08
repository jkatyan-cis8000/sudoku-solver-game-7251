"""Providers for Sudoku game.

Cross-cutting concerns like logging, metrics, etc.
"""

from __future__ import annotations


class Logger:
    """Simple logger for the application."""

    def __init__(self, verbose: bool = False):
        """Initialize logger."""
        self.verbose = verbose

    def info(self, message: str) -> None:
        """Log an info message."""
        if self.verbose:
            print(f"[INFO] {message}")

    def error(self, message: str) -> None:
        """Log an error message."""
        print(f"[ERROR] {message}")

    def debug(self, message: str) -> None:
        """Log a debug message."""
        if self.verbose:
            print(f"[DEBUG] {message}")
