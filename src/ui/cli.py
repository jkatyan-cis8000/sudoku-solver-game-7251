"""CLI user interface for Sudoku game."""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from src.config import DIFFICULTY_VALUES, GRID_SIZE
from src.service.game import Game
from src.service.puzzle import generate_puzzle
from src.types import Difficulty

if TYPE_CHECKING:
    from src.service.game import Game


class CLI:
    """Command-line interface for Sudoku game."""

    def __init__(self):
        """Initialize the CLI."""
        self.game: Game | None = None

    def run(self) -> int:
        """Run the CLI game loop. Returns exit code."""
        self._print_welcome()
        
        difficulty = self._select_difficulty()
        self.game = Game(difficulty=difficulty)
        
        puzzle = generate_puzzle(difficulty)
        self.game.start(puzzle.grid)
        
        self._print_grid()
        
        while not self.game.get_state().completed:
            if not self._handle_input():
                return 1
        
        self._print_grid()
        print("\n🎉 You won! Puzzle solved correctly!")
        return 0

    def _print_welcome(self) -> None:
        """Print welcome message."""
        print("=" * 40)
        print("       SUDOKU SOLVER GAME")
        print("=" * 40)
        print("Instructions:")
        print("- Enter moves as: row col value (e.g., '1 2 5')")
        print("- Rows and columns are 0-indexed (0-8)")
        print("- Values are 1-9")
        print("- Enter 'quit' to exit")
        print("- Enter 'hint' for a suggestion")
        print("- Enter 'show' to display the grid")
        print("- Enter 'reset' to restart current game")
        print()

    def _select_difficulty(self) -> Difficulty:
        """Select difficulty level from user input."""
        print("\nSelect difficulty:")
        for num, name in DIFFICULTY_VALUES.items():
            print(f"  {num}. {name}")
        
        while True:
            try:
                choice = input("\nEnter choice (1-4): ").strip()
                choice_int = int(choice)
                if choice_int in DIFFICULTY_VALUES:
                    return Difficulty(choice_int)
                print("Invalid choice. Please enter 1-4.")
            except ValueError:
                print("Invalid input. Please enter a number 1-4.")

    def _print_grid(self) -> None:
        """Print the current grid state."""
        if self.game is None:
            return
        
        state = self.game.get_state()
        print("\n" + "=" * 25)
        
        for r in range(GRID_SIZE):
            row_str = ""
            for c in range(GRID_SIZE):
                val = state.grid[r][c]
                cell_str = str(val) if val is not None else "."
                row_str += cell_str + " "
                
                if (c + 1) % 3 == 0 and c != 8:
                    row_str += "| "
            
            print(row_str.rstrip())
            
            if (r + 1) % 3 == 0 and r != 8:
                print("-" * 25)
        
        print("=" * 25)
        print(f"Mistakes: {state.mistakes}/{state.max_mistakes}")
        if state.completed:
            print("Status: Completed!")

    def _handle_input(self) -> bool:
        """Handle user input. Returns False if game should quit."""
        try:
            user_input = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGame interrupted. Quitting...")
            return False
        
        if user_input.lower() == "quit":
            print("Thanks for playing!")
            return False
        
        if user_input.lower() == "show":
            self._print_grid()
            return True
        
        if user_input.lower() == "hint":
            self._handle_hint()
            return True
        
        if user_input.lower() == "reset":
            self._handle_reset()
            return True
        
        return self._handle_move(user_input)

    def _handle_move(self, input_str: str) -> bool:
        """Handle a move input."""
        parts = input_str.split()
        if len(parts) != 3:
            print("Invalid format. Use: row col value (e.g., '1 2 5')")
            return True
        
        try:
            row = int(parts[0])
            col = int(parts[1])
            value = int(parts[2])
        except ValueError:
            print("Invalid input. All values must be integers.")
            return True
        
        if not (0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE):
            print(f"Row and column must be between 0 and {GRID_SIZE - 1}.")
            return True
        
        if not (1 <= value <= 9):
            print("Value must be between 1 and 9.")
            return True
        
        success, message = self.game.make_move(row, col, value)
        print(message)
        self._print_grid()
        
        return True

    def _handle_hint(self) -> None:
        """Handle hint request."""
        if self.game is None:
            return
        
        hint = self.game.get_hint()
        if hint is None:
            print("No hints available - puzzle might be complete or invalid.")
        else:
            row, col, value = hint
            print(f"Hint: Place {value} at row {row}, column {col}")

    def _handle_reset(self) -> None:
        """Handle game reset."""
        if self.game is None:
            return
        self.game.reset()
        print("Game reset!")
        self._print_grid()
