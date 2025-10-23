"""
Core Tic-Tac-Toe game logic module.

Handles board state, move validation, win detection, and game rules.
"""

from typing import List, Optional, Tuple
from enum import Enum


class Player(Enum):
    """Enumeration for player types."""
    X = "X"
    O = "O"
    EMPTY = " "


class GameResult(Enum):
    """Enumeration for game results."""
    WIN_X = "X wins!"
    WIN_O = "O wins!"
    DRAW = "It's a draw!"
    ONGOING = "Game in progress"


class TicTacToeGame:
    """
    Manages the Tic-Tac-Toe game state and rules.
    
    Attributes:
        board: 3x3 grid representing game board
        current_player: Player whose turn it is
        game_over: Whether the game has ended
        result: Result of the game
    """
    
    def __init__(self):
        """Initialize a new game with empty board."""
        self.board: List[List[Player]] = [
            [Player.EMPTY, Player.EMPTY, Player.EMPTY],
            [Player.EMPTY, Player.EMPTY, Player.EMPTY],
            [Player.EMPTY, Player.EMPTY, Player.EMPTY]
        ]
        self.current_player: Player = Player.X
        self.game_over: bool = False
        self.result: GameResult = GameResult.ONGOING
    
    def reset(self) -> None:
        """Reset the game to initial state."""
        self.__init__()
    
    def make_move(self, row: int, col: int) -> bool:
        """
        Attempt to place current player's mark at specified position.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            True if move was valid and made, False otherwise
        """
        # Validate move
        if not self._is_valid_move(row, col):
            return False
        
        # Make move
        self.board[row][col] = self.current_player
        
        # Check for game end
        self._check_game_end()
        
        # Switch player if game continues
        if not self.game_over:
            self._switch_player()
        
        return True
    
    def _is_valid_move(self, row: int, col: int) -> bool:
        """
        Check if a move is valid.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            True if move is valid, False otherwise
        """
        # Check bounds
        if not (0 <= row < 3 and 0 <= col < 3):
            return False
        
        # Check if cell is empty
        if self.board[row][col] != Player.EMPTY:
            return False
        
        # Check if game is over
        if self.game_over:
            return False
        
        return True
    
    def _switch_player(self) -> None:
        """Switch to the other player."""
        self.current_player = Player.O if self.current_player == Player.X else Player.X
    
    def _check_game_end(self) -> None:
        """Check if game has ended (win or draw)."""
        winner = self._check_winner()
        
        if winner == Player.X:
            self.game_over = True
            self.result = GameResult.WIN_X
        elif winner == Player.O:
            self.game_over = True
            self.result = GameResult.WIN_O
        elif self._is_board_full():
            self.game_over = True
            self.result = GameResult.DRAW
    
    def _check_winner(self) -> Optional[Player]:
        """
        Check if there is a winner.
        
        Returns:
            Winning player or None if no winner
        """
        # Check rows
        for row in range(3):
            if (self.board[row][0] == self.board[row][1] == self.board[row][2] and 
                self.board[row][0] != Player.EMPTY):
                return self.board[row][0]
        
        # Check columns
        for col in range(3):
            if (self.board[0][col] == self.board[1][col] == self.board[2][col] and 
                self.board[0][col] != Player.EMPTY):
                return self.board[0][col]
        
        # Check diagonals
        if (self.board[0][0] == self.board[1][1] == self.board[2][2] and 
            self.board[0][0] != Player.EMPTY):
            return self.board[0][0]
        
        if (self.board[0][2] == self.board[1][1] == self.board[2][0] and 
            self.board[0][2] != Player.EMPTY):
            return self.board[0][2]
        
        return None
    
    def _is_board_full(self) -> bool:
        """
        Check if the board is completely filled.
        
        Returns:
            True if board is full, False otherwise
        """
        for row in self.board:
            for cell in row:
                if cell == Player.EMPTY:
                    return False
        return True
    
    def get_available_moves(self) -> List[Tuple[int, int]]:
        """
        Get list of all available moves.
        
        Returns:
            List of (row, col) tuples for empty cells
        """
        moves = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == Player.EMPTY:
                    moves.append((row, col))
        return moves
    
    def get_board_copy(self) -> List[List[Player]]:
        """
        Get a deep copy of the current board state.
        
        Returns:
            Copy of the board
        """
        return [row[:] for row in self.board]
    
    def __str__(self) -> str:
        """String representation of the board."""
        lines = []
        for row in self.board:
            lines.append(" | ".join(cell.value for cell in row))
            lines.append("-" * 9)
        return "\n".join(lines[:-1])  # Remove last separator
