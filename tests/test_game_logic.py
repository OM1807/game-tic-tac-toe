"""
Unit tests for game logic module.

Tests all core game functionality including move validation,
win detection, and game state management.
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from game_logic import TicTacToeGame, Player, GameResult


class TestTicTacToeGame:
    """Test suite for TicTacToeGame class."""
    
    def test_initial_state(self):
        """Test game initializes with correct state."""
        game = TicTacToeGame()
        
        # Board should be empty
        for row in game.board:
            for cell in row:
                assert cell == Player.EMPTY
        
        # X goes first
        assert game.current_player == Player.X
        
        # Game should not be over
        assert game.game_over is False
        assert game.result == GameResult.ONGOING
    
    def test_valid_move(self):
        """Test making valid moves."""
        game = TicTacToeGame()
        
        # First move should succeed
        assert game.make_move(0, 0) is True
        assert game.board[0][0] == Player.X
        
        # Player should switch
        assert game.current_player == Player.O
        
        # Second move should succeed
        assert game.make_move(1, 1) is True
        assert game.board[1][1] == Player.O
        assert game.current_player == Player.X
    
    def test_invalid_move_occupied_cell(self):
        """Test that moves to occupied cells are rejected."""
        game = TicTacToeGame()
        
        game.make_move(0, 0)
        
        # Try to place on same cell
        assert game.make_move(0, 0) is False
        
        # Player should not switch
        assert game.current_player == Player.O
    
    def test_invalid_move_out_of_bounds(self):
        """Test that moves outside board are rejected."""
        game = TicTacToeGame()
        
        assert game.make_move(-1, 0) is False
        assert game.make_move(0, -1) is False
        assert game.make_move(3, 0) is False
        assert game.make_move(0, 3) is False
    
    def test_win_horizontal(self):
        """Test horizontal win detection."""
        game = TicTacToeGame()
        
        # X wins on top row
        game.make_move(0, 0)  # X
        game.make_move(1, 0)  # O
        game.make_move(0, 1)  # X
        game.make_move(1, 1)  # O
        game.make_move(0, 2)  # X - wins
        
        assert game.game_over is True
        assert game.result == GameResult.WIN_X
    
    def test_win_vertical(self):
        """Test vertical win detection."""
        game = TicTacToeGame()
        
        # O wins on middle column
        game.make_move(0, 0)  # X
        game.make_move(0, 1)  # O
        game.make_move(1, 0)  # X
        game.make_move(1, 1)  # O
        game.make_move(2, 2)  # X
        game.make_move(2, 1)  # O - wins
        
        assert game.game_over is True
        assert game.result == GameResult.WIN_O
    
    def test_win_diagonal_top_left(self):
        """Test diagonal win (top-left to bottom-right)."""
        game = TicTacToeGame()
        
        # X wins on main diagonal
        game.make_move(0, 0)  # X
        game.make_move(0, 1)  # O
        game.make_move(1, 1)  # X
        game.make_move(0, 2)  # O
        game.make_move(2, 2)  # X - wins
        
        assert game.game_over is True
        assert game.result == GameResult.WIN_X
    
    def test_win_diagonal_top_right(self):
        """Test diagonal win (top-right to bottom-left)."""
        game = TicTacToeGame()
        
        # O wins on anti-diagonal
        game.make_move(0, 0)  # X
        game.make_move(0, 2)  # O
        game.make_move(1, 0)  # X
        game.make_move(1, 1)  # O
        game.make_move(2, 2)  # X
        game.make_move(2, 0)  # O - wins
        
        assert game.game_over is True
        assert game.result == GameResult.WIN_O
    
    def test_draw(self):
        """Test draw detection."""
        game = TicTacToeGame()
        
        # Create a draw scenario
        game.make_move(0, 0)  # X
        game.make_move(0, 1)  # O
        game.make_move(0, 2)  # X
        game.make_move(1, 0)  # O
        game.make_move(1, 1)  # X
        game.make_move(2, 0)  # O
        game.make_move(1, 2)  # X
        game.make_move(2, 2)  # O
        game.make_move(2, 1)  # X - draw
        
        assert game.game_over is True
        assert game.result == GameResult.DRAW
    
    def test_no_moves_after_game_over(self):
        """Test that moves are rejected after game ends."""
        game = TicTacToeGame()
        
        # Create quick win
        game.make_move(0, 0)  # X
        game.make_move(1, 0)  # O
        game.make_move(0, 1)  # X
        game.make_move(1, 1)  # O
        game.make_move(0, 2)  # X - wins
        
        # Try to make another move
        assert game.make_move(2, 2) is False
    
    def test_reset(self):
        """Test game reset functionality."""
        game = TicTacToeGame()
        
        # Play some moves
        game.make_move(0, 0)
        game.make_move(1, 1)
        
        # Reset
        game.reset()
        
        # Check initial state restored
        for row in game.board:
            for cell in row:
                assert cell == Player.EMPTY
        
        assert game.current_player == Player.X
        assert game.game_over is False
        assert game.result == GameResult.ONGOING
    
    def test_get_available_moves(self):
        """Test getting list of available moves."""
        game = TicTacToeGame()
        
        # Initially all 9 cells available
        moves = game.get_available_moves()
        assert len(moves) == 9
        
        # Make some moves
        game.make_move(0, 0)
        game.make_move(1, 1)
        
        moves = game.get_available_moves()
        assert len(moves) == 7
        assert (0, 0) not in moves
        assert (1, 1) not in moves
    
    def test_get_board_copy(self):
        """Test getting board copy doesn't affect original."""
        game = TicTacToeGame()
        
        game.make_move(0, 0)
        
        board_copy = game.get_board_copy()
        board_copy[1][1] = Player.O
        
        # Original should be unchanged
        assert game.board[1][1] == Player.EMPTY
    
    def test_string_representation(self):
        """Test board string representation."""
        game = TicTacToeGame()
        
        game.make_move(0, 0)  # X
        game.make_move(1, 1)  # O
        
        board_str = str(game)
        
        assert 'X' in board_str
        assert 'O' in board_str
        assert '|' in board_str
