"""
Tic-Tac-Toe game package.

A classic Tic-Tac-Toe game with GUI supporting human vs human
and human vs AI gameplay modes.
"""

__version__ = "1.0.0"
__author__ = "AI Code Generator"

from .game_logic import TicTacToeGame, Player, GameResult
from .ai_player import AIPlayer
from .gui import TicTacToeGUI

__all__ = [
    "TicTacToeGame",
    "Player",
    "GameResult",
    "AIPlayer",
    "TicTacToeGUI"
]
