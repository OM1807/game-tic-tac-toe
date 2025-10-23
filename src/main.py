#!/usr/bin/env python3
"""
Main entry point for Tic-Tac-Toe game application.

Run this file to start the game with GUI.
"""

import tkinter as tk
from gui import TicTacToeGUI


def main():
    """Initialize and run the Tic-Tac-Toe GUI application."""
    root = tk.Tk()
    app = TicTacToeGUI(root)
    app.run()


if __name__ == "__main__":
    main()
