"""
Unit tests for AI player module.

Tests AI move selection and minimax algorithm behavior.
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from game_logic import TicTacToeGame, Player
from ai_player import AIPlayer


class TestAIPlayer:
    """Test suite for AIPlayer class."""
    
    def test_ai_initialization(self):
        """Test AI player initializes correctly."""
        ai = AIPlayer(Player.O)
        
        assert ai.player_mark == Player.O
        assert ai.opponent_mark == Player.X
        assert ai.difficulty == "hard"
    
    def test_ai_wins_when_possible(self):
        """Test AI takes winning move when available."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Setup: O has two in a row, can win
        game.board[0][0] = Player.O
        game.board[0][1] = Player.O
        game.board[1][0] = Player.X
        game.board[1][1] = Player.X
        
        move = ai.get_best_move(game)
        
        # AI should complete the row to win
        assert move == (0, 2)
    
    def test_ai_blocks_opponent_win(self):
        """Test AI blocks opponent's winning move."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Setup: X has two in a row, about to win
        game.board[0][0] = Player.X
        game.board[0][1] = Player.X
        # O needs to block at (0, 2)
        
        move = ai.get_best_move(game)
        
        # AI should block the winning move
        assert move == (0, 2)
    
    def test_ai_takes_center_when_optimal(self):
        """Test AI takes center position when it's the best move."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # X takes corner
        game.board[0][0] = Player.X
        
        move = ai.get_best_move(game)
        
        # Center is often the best response to corner
        # This is a strategic test - AI should prefer center or corner
        assert move in [(1, 1), (0, 2), (2, 0), (2, 2)]
    
    def test_ai_handles_empty_board(self):
        """Test AI can make a move on empty board."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.X)
        
        move = ai.get_best_move(game)
        
        # Should return a valid move
        assert move is not None
        assert 0 <= move[0] < 3
        assert 0 <= move[1] < 3
    
    def test_ai_handles_full_board(self):
        """Test AI returns None when board is full."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Fill the board
        game.board = [
            [Player.X, Player.O, Player.X],
            [Player.O, Player.X, Player.O],
            [Player.O, Player.X, Player.O]
        ]
        
        move = ai.get_best_move(game)
        
        assert move is None
    
    def test_ai_handles_single_move_left(self):
        """Test AI handles board with only one move available."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Fill board except one cell
        game.board = [
            [Player.X, Player.O, Player.X],
            [Player.O, Player.X, Player.O],
            [Player.O, Player.X, Player.EMPTY]
        ]
        
        move = ai.get_best_move(game)
        
        assert move == (2, 2)
    
    def test_ai_creates_fork_opportunity(self):
        """Test AI creates winning opportunities (fork)."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Setup where AI can create a fork
        game.board[1][1] = Player.O  # Center
        game.board[0][0] = Player.X  # Corner
        
        move = ai.get_best_move(game)
        
        # AI should make a strategic move (corner or edge)
        assert move is not None
        row, col = move
        assert game.board[row][col] == Player.EMPTY
    
    def test_ai_never_loses_perfect_play(self):
        """Test that AI never loses when playing optimally from start."""
        game = TicTacToeGame()
        ai_x = AIPlayer(Player.X)
        ai_o = AIPlayer(Player.O)
        
        # Play full game with both AIs
        while not game.game_over:
            if game.current_player == Player.X:
                move = ai_x.get_best_move(game)
            else:
                move = ai_o.get_best_move(game)
            
            if move:
                game.make_move(*move)
        
        # With perfect play, game should be a draw
        from game_logic import GameResult
        assert game.result == GameResult.DRAW
    
    def test_ai_prefers_faster_wins(self):
        """Test AI prefers winning quickly over slowly."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Setup where O can win immediately or later
        game.board[0][0] = Player.O
        game.board[0][1] = Player.O
        # Can win at (0, 2)
        
        game.board[1][0] = Player.X
        game.board[2][0] = Player.X
        
        move = ai.get_best_move(game)
        
        # Should take immediate win
        assert move == (0, 2)
    
    def test_ai_works_as_player_x(self):
        """Test AI functions correctly when playing as X."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.X)
        
        move = ai.get_best_move(game)
        
        assert move is not None
        assert game.board[move[0]][move[1]] == Player.EMPTY
    
    def test_ai_works_as_player_o(self):
        """Test AI functions correctly when playing as O."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Make a move first
        game.make_move(0, 0)
        
        move = ai.get_best_move(game)
        
        assert move is not None
        assert game.board[move[0]][move[1]] == Player.EMPTY
