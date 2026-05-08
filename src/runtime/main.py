"""Runtime entry point for Sudoku game."""

from __future__ import annotations

from src.ui.cli import CLI


def main() -> int:
    """Main entry point for the Sudoku game."""
    cli = CLI()
    return cli.run()


if __name__ == "__main__":
    import sys
    sys.exit(main())
