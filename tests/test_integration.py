"""
Integration tests for complete game scenarios.

Tests end-to-end gameplay scenarios and component interactions.
"""

import pytest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from game_logic import TicTacToeGame, Player, GameResult
from ai_player import AIPlayer


class TestGameIntegration:
    """Integration tests for complete game scenarios."""
    
    def test_complete_game_human_vs_human(self):
        """Test complete human vs human game."""
        game = TicTacToeGame()
        
        # Simulate a complete game
        moves = [
            (0, 0),  # X
            (1, 1),  # O
            (0, 1),  # X
            (2, 2),  # O
            (0, 2),  # X wins
        ]
        
        for move in moves[:-1]:
            assert game.make_move(*move) is True
            assert game.game_over is False
        
        # Final winning move
        assert game.make_move(*moves[-1]) is True
        assert game.game_over is True
        assert game.result == GameResult.WIN_X
    
    def test_complete_game_human_vs_ai(self):
        """Test complete human vs AI game."""
        game = TicTacToeGame()
        ai = AIPlayer(Player.O)
        
        # Simulate game where human is X, AI is O
        game.make_move(0, 0)  # Human move
        assert game.current_player == Player.O
        
        # AI makes move
        ai_move = ai.get_best_move(game)
        assert ai_move is not None
        game.make_move(*ai_move)
        assert game.current_player == Player.X
        
        # Continue until game ends
        max_moves = 7  # Prevent infinite loop
        moves_made = 2
        
        while not game.game_over and moves_made < max_moves:
            # Human move (simple strategy)
            available = game.get_available_moves()
            if available:
                game.make_move(*available[0])
                moves_made += 1
            
            if not game.game_over:
                # AI move
                ai_move = ai.get_best_move(game)
                if ai_move:
                    game.make_move(*ai_move)
                    moves_made += 1
        
        # Game should end in win or draw
        assert game.result in [GameResult.WIN_X, GameResult.WIN_O, GameResult.DRAW]
    
    def test_ai_vs_ai_always_draws(self):
        """Test that two perfect AIs always draw."""
        game = TicTacToeGame()
        ai_x = AIPlayer(Player.X)
        ai_o = AIPlayer(Player.O)
        
        while not game.game_over:
            if game.current_player == Player.X:
                move = ai_x.get_best_move(game)
            else:
                move = ai_o.get_best_move(game)
            
            if move:
                game.make_move(*move)
            else:
                break
        
        assert game.game_over is True
        assert game.result == GameResult.DRAW
    
    def test_game_reset_and_replay(self):
        """Test resetting and replaying a game."""
        game = TicTacToeGame()
        
        # Play first game
        game.make_move(0, 0)
        game.make_move(1, 1)
        game.make_move(0, 1)
        
        # Reset
        game.reset()
        
        # Play second game
        game.make_move(1, 1)
        assert game.board[1][1] == Player.X
        assert game.current_player == Player.O
        
        # First game moves should be gone
        assert game.board[0][0] == Player.EMPTY
        assert game.board[0][1] == Player.EMPTY
    
    def test_all_winning_patterns(self):
        """Test all possible winning patterns are detected."""
        winning_patterns = [
            # Horizontal wins
            [(0, 0), (0, 1), (0, 2)],  # Top row
            [(1, 0), (1, 1), (1, 2)],  # Middle row
            [(2, 0), (2, 1), (2, 2)],  # Bottom row
            # Vertical wins
            [(0, 0), (1, 0), (2, 0)],  # Left column
            [(0, 1), (1, 1), (2, 1)],  # Middle column
            [(0, 2), (1, 2), (2, 2)],  # Right column
            # Diagonal wins
            [(0, 0), (1, 1), (2, 2)],  # Main diagonal
            [(0, 2), (1, 1), (2, 0)],  # Anti-diagonal
        ]
        
        for pattern in winning_patterns:
            game = TicTacToeGame()
            
            # X makes winning moves
            for i, (row, col) in enumerate(pattern):
                game.board[row][col] = Player.X
                
                # O makes non-interfering moves
                if i < len(pattern) - 1:
                    # Place O somewhere that doesn't interfere
                    for r in range(3):
                        for c in range(3):
                            if game.board[r][c] == Player.EMPTY and (r, c) not in pattern:
                                game.board[r][c] = Player.O
                                break
                        else:
                            continue
                        break
            
            # Manually check for win
            winner = game._check_winner()
            assert winner == Player.X, f"Failed to detect win for pattern {pattern}"
    
    def test_game_with_invalid_moves_mixed_in(self):
        """Test game handles invalid moves gracefully."""
        game = TicTacToeGame()
        
        # Valid move
        assert game.make_move(0, 0) is True
        current_player = game.current_player
        
        # Invalid move (out of bounds) - should not change state
        assert game.make_move(5, 5) is False
        assert game.current_player == current_player
        
        # Invalid move (occupied cell) - should not change state
        assert game.make_move(0, 0) is False
        assert game.current_player == current_player
        
        # Valid move should still work
        assert game.make_move(1, 1) is True
    
    def test_ai_difficulty_setting(self):
        """Test AI accepts difficulty parameter."""
        ai_easy = AIPlayer(Player.O, difficulty="easy")
        ai_hard = AIPlayer(Player.O, difficulty="hard")
        
        assert ai_easy.difficulty == "easy"
        assert ai_hard.difficulty == "hard"
        
        # Both should still make valid moves
        game = TicTacToeGame()
        move_easy = ai_easy.get_best_move(game)
        move_hard = ai_hard.get_best_move(game)
        
        assert move_easy is not None
        assert move_hard is not None
