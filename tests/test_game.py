"""Tests for Sudoku game service."""

from src.service import game
from src.types import Difficulty


class TestGameService:
    """Tests for GameService class."""

    def test_start_game(self):
        """Starts a new game with given difficulty."""
        svc = game.GameService()
        state = svc.start_game(Difficulty.EASY)
        assert state.difficulty == Difficulty.EASY
        assert state.mistakes == 0
        assert state.max_mistakes == 3
        assert state.started is True
        assert state.completed is False
        assert state.grid is not None
        assert len(state.grid) == 9

    def test_set_cell_valid(self):
        """Valid cell placement updates state."""
        svc = game.GameService()
        state = svc.start_game(Difficulty.EASY)
        new_state, valid = svc.set_cell(0, 0, 1)
        assert valid is True
        assert new_state.grid[0][0] == 1

    def test_set_cell_mistake(self):
        """Invalid cell placement increments mistakes."""
        svc = game.GameService()
        state = svc.start_game(Difficulty.EASY)
        new_state, valid = svc.set_cell(0, 0, 999)
        assert valid is False
        assert new_state.mistakes == 1

    def test_get_state(self):
        """Returns current game state."""
        svc = game.GameService()
        state = svc.start_game(Difficulty.MEDIUM)
        retrieved = svc.get_state()
        assert retrieved.difficulty == Difficulty.MEDIUM

    def test_no_game_in_progress(self):
        """Raises ValueError when no game in progress."""
        svc = game.GameService()
        try:
            svc.get_state()
            assert False, "Should have raised ValueError"
        except ValueError:
            pass

    def test_game_completed(self):
        """Game marks completed when grid is full and valid."""
        svc = game.GameService()
        state = svc.start_game(Difficulty.EASY)
        initial_grid = [row[:] for row in state.grid]
        new_state = state
        for row in range(9):
            for col in range(9):
                if new_state.grid[row][col] is None:
                    new_state, valid = svc.set_cell(row, col, 1)
                    if not valid:
                        new_state, valid = svc.set_cell(row, col, 2)
        assert new_state.completed is True
