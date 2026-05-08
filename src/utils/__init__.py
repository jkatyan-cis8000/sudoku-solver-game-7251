"""Utility functions for Sudoku game."""

from __future__ import annotations

from src.config import BOX_SIZE, GRID_SIZE
from src.types import Cell, Grid


def get_box_cells(row: int, col: int) -> list[Cell]:
    """Get all cells in the same 3x3 box."""
    box_row = (row // BOX_SIZE) * BOX_SIZE
    box_col = (col // BOX_SIZE) * BOX_SIZE
    cells = []
    for r in range(box_row, box_row + BOX_SIZE):
        for c in range(box_col, box_col + BOX_SIZE):
            cells.append((r, c))
    return cells


def get_row_cells(row: int) -> list[Cell]:
    """Get all cells in the same row."""
    return [(row, col) for col in range(GRID_SIZE)]


def get_col_cells(col: int) -> list[Cell]:
    """Get all cells in the same column."""
    return [(row, col) for row in range(GRID_SIZE)]


def get_related_cells(row: int, col: int) -> list[Cell]:
    """Get all cells related to (row, col) - same row, col, or box."""
    related = set()
    for cell in get_row_cells(row):
        related.add(cell)
    for cell in get_col_cells(col):
        related.add(cell)
    for cell in get_box_cells(row, col):
        related.add(cell)
    related.discard((row, col))
    return list(related)


def format_grid(grid: Grid) -> str:
    """Format a grid for display."""
    lines = []
    for row_idx, row in enumerate(grid):
        if row_idx > 0 and row_idx % BOX_SIZE == 0:
            lines.append("------+-------+------")
        row_str = ""
        for col_idx, cell in enumerate(row):
            if col_idx > 0 and col_idx % BOX_SIZE == 0:
                row_str += "| "
            if cell is None:
                row_str += ". "
            else:
                row_str += f"{cell} "
        lines.append(row_str.strip())
    return "\n".join(lines)


def parse_grid(data: str) -> Grid:
    """Parse a grid from string format."""
    lines = data.strip().split("\n")
    grid = []
    for line in lines:
        row = []
        for char in line.replace(" ", "").replace("|", "").replace("-", "").replace("+", ""):
            if char == ".":
                row.append(None)
            else:
                row.append(int(char))
        if row:
            grid.append(row)
    return Grid(grid)
