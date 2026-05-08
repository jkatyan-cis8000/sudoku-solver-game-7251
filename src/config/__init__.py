"""Configuration constants for Sudoku game."""

GRID_SIZE = 9
BOX_SIZE = 3
MAX_DIFFICULTY = 4

DIFFICULTY_VALUES = {
    1: "Easy",
    2: "Medium",
    3: "Hard",
    4: "Expert",
}

DIFFICULTY_REMOVE_COUNT = {
    1: 30,
    2: 40,
    3: 50,
    4: 60,
}

MISTAKE_LIMIT = 3
