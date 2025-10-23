"""
AI player implementation using Minimax algorithm with alpha-beta pruning.

Provides intelligent opponent for single-player mode.
"""

from typing import Tuple, Optional
import math

try:
    from .game_logic import TicTacToeGame, Player
except ImportError:
    from game_logic import TicTacToeGame, Player


class AIPlayer:
    """
    AI opponent using Minimax algorithm.
    
    Attributes:
        player_mark: The mark (X or O) the AI is playing as
        difficulty: AI difficulty level (not currently used, for future expansion)
    """
    
    def __init__(self, player_mark: Player, difficulty: str = "hard"):
        """
        Initialize AI player.
        
        Args:
            player_mark: The player mark (X or O) for AI
            difficulty: Difficulty level ("easy", "medium", "hard")
        """
        self.player_mark = player_mark
        self.opponent_mark = Player.O if player_mark == Player.X else Player.X
        self.difficulty = difficulty
    
    def get_best_move(self, game: TicTacToeGame) -> Optional[Tuple[int, int]]:
        """
        Calculate the best move for current game state.
        
        Args:
            game: Current game state
            
        Returns:
            (row, col) tuple for best move, or None if no moves available
        """
        available_moves = game.get_available_moves()
        
        if not available_moves:
            return None
        
        # If only one move available, take it
        if len(available_moves) == 1:
            return available_moves[0]
        
        # Use minimax algorithm to find best move
        best_score = -math.inf
        best_move = None
        
        for move in available_moves:
            # Simulate move
            row, col = move
            game.board[row][col] = self.player_mark
            
            # Calculate score for this move
            score = self._minimax(game, 0, False, -math.inf, math.inf)
            
            # Undo move
            game.board[row][col] = Player.EMPTY
            
            # Update best move if this is better
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def _minimax(self, game: TicTacToeGame, depth: int, is_maximizing: bool, 
                 alpha: float, beta: float) -> float:
        """
        Minimax algorithm with alpha-beta pruning.
        
        Args:
            game: Current game state
            depth: Current depth in game tree
            is_maximizing: Whether this is AI's turn (maximizing) or opponent's (minimizing)
            alpha: Alpha value for pruning
            beta: Beta value for pruning
            
        Returns:
            Score for this game state
        """
        # Check terminal states
        winner = game._check_winner()
        
        if winner == self.player_mark:
            return 10 - depth  # Prefer faster wins
        elif winner == self.opponent_mark:
            return depth - 10  # Prefer slower losses
        elif game._is_board_full():
            return 0  # Draw
        
        available_moves = game.get_available_moves()
        
        if is_maximizing:
            # AI's turn - maximize score
            max_score = -math.inf
            
            for move in available_moves:
                row, col = move
                game.board[row][col] = self.player_mark
                
                score = self._minimax(game, depth + 1, False, alpha, beta)
                
                game.board[row][col] = Player.EMPTY
                
                max_score = max(max_score, score)
                alpha = max(alpha, score)
                
                # Alpha-beta pruning
                if beta <= alpha:
                    break
            
            return max_score
        else:
            # Opponent's turn - minimize score
            min_score = math.inf
            
            for move in available_moves:
                row, col = move
                game.board[row][col] = self.opponent_mark
                
                score = self._minimax(game, depth + 1, True, alpha, beta)
                
                game.board[row][col] = Player.EMPTY
                
                min_score = min(min_score, score)
                beta = min(beta, score)
                
                # Alpha-beta pruning
                if beta <= alpha:
                    break
            
            return min_score
    
    def _evaluate_position(self, game: TicTacToeGame) -> float:
        """
        Evaluate the current board position.
        
        Args:
            game: Current game state
            
        Returns:
            Score indicating favorability for AI
        """
        winner = game._check_winner()
        
        if winner == self.player_mark:
            return 1.0
        elif winner == self.opponent_mark:
            return -1.0
        else:
            return 0.0
