"""
Tkinter-based GUI for Tic-Tac-Toe game.

Provides interactive game board and controls for both human vs human
and human vs AI gameplay modes.
"""

import tkinter as tk
from tkinter import messagebox, font
from typing import List, Optional

try:
    from .game_logic import TicTacToeGame, Player, GameResult
    from .ai_player import AIPlayer
except ImportError:
    from game_logic import TicTacToeGame, Player, GameResult
    from ai_player import AIPlayer


class TicTacToeGUI:
    """
    Main GUI application for Tic-Tac-Toe.
    
    Attributes:
        root: Main Tkinter window
        game: Game logic instance
        ai_player: AI player instance (None in human vs human mode)
        buttons: 3x3 grid of cell buttons
        game_mode: "hvh" (human vs human) or "hvai" (human vs AI)
    """
    
    # UI Configuration
    WINDOW_TITLE = "Tic-Tac-Toe"
    WINDOW_SIZE = "500x600"
    BUTTON_SIZE = 15
    BUTTON_FONT_SIZE = 24
    STATUS_FONT_SIZE = 14
    BG_COLOR = "#2C3E50"
    BUTTON_BG = "#34495E"
    BUTTON_ACTIVE = "#16A085"
    X_COLOR = "#E74C3C"
    O_COLOR = "#3498DB"
    TEXT_COLOR = "#ECF0F1"
    
    def __init__(self, root: tk.Tk):
        """
        Initialize the GUI application.
        
        Args:
            root: Main Tkinter window
        """
        self.root = root
        self.game = TicTacToeGame()
        self.ai_player: Optional[AIPlayer] = None
        self.game_mode = "hvh"  # Default to human vs human
        self.buttons: List[List[tk.Button]] = []
        
        self._setup_window()
        self._create_menu()
        self._create_status_label()
        self._create_board()
        self._create_control_buttons()
        
        # Show mode selection on startup
        self.root.after(100, self._select_game_mode)
    
    def _setup_window(self) -> None:
        """Configure main window properties."""
        self.root.title(self.WINDOW_TITLE)
        self.root.geometry(self.WINDOW_SIZE)
        self.root.configure(bg=self.BG_COLOR)
        self.root.resizable(False, False)
    
    def _create_menu(self) -> None:
        """Create menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Game menu
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Game", menu=game_menu)
        game_menu.add_command(label="New Game", command=self._new_game)
        game_menu.add_command(label="Change Mode", command=self._select_game_mode)
        game_menu.add_separator()
        game_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
    
    def _create_status_label(self) -> None:
        """Create status label to show current player and game state."""
        self.status_label = tk.Label(
            self.root,
            text="Player X's turn",
            font=("Arial", self.STATUS_FONT_SIZE, "bold"),
            bg=self.BG_COLOR,
            fg=self.TEXT_COLOR,
            pady=20
        )
        self.status_label.pack()
    
    def _create_board(self) -> None:
        """Create 3x3 grid of buttons for game board."""
        board_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        board_frame.pack(pady=10)
        
        button_font = font.Font(family="Arial", size=self.BUTTON_FONT_SIZE, weight="bold")
        
        for row in range(3):
            button_row = []
            for col in range(3):
                button = tk.Button(
                    board_frame,
                    text=" ",
                    font=button_font,
                    width=5,
                    height=2,
                    bg=self.BUTTON_BG,
                    fg=self.TEXT_COLOR,
                    activebackground=self.BUTTON_ACTIVE,
                    command=lambda r=row, c=col: self._cell_clicked(r, c)
                )
                button.grid(row=row, column=col, padx=5, pady=5)
                button_row.append(button)
            self.buttons.append(button_row)
    
    def _create_control_buttons(self) -> None:
        """Create control buttons (New Game, Change Mode)."""
        control_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        control_frame.pack(pady=20)
        
        new_game_btn = tk.Button(
            control_frame,
            text="New Game",
            font=("Arial", 12, "bold"),
            bg="#27AE60",
            fg="white",
            activebackground="#229954",
            width=12,
            height=2,
            command=self._new_game
        )
        new_game_btn.grid(row=0, column=0, padx=10)
        
        mode_btn = tk.Button(
            control_frame,
            text="Change Mode",
            font=("Arial", 12, "bold"),
            bg="#2980B9",
            fg="white",
            activebackground="#21618C",
            width=12,
            height=2,
            command=self._select_game_mode
        )
        mode_btn.grid(row=0, column=1, padx=10)
    
    def _select_game_mode(self) -> None:
        """Show dialog to select game mode."""
        mode_window = tk.Toplevel(self.root)
        mode_window.title("Select Game Mode")
        mode_window.geometry("350x200")
        mode_window.configure(bg=self.BG_COLOR)
        mode_window.transient(self.root)
        mode_window.grab_set()
        
        label = tk.Label(
            mode_window,
            text="Choose Game Mode:",
            font=("Arial", 14, "bold"),
            bg=self.BG_COLOR,
            fg=self.TEXT_COLOR,
            pady=20
        )
        label.pack()
        
        def set_mode(mode: str):
            self.game_mode = mode
            if mode == "hvai":
                self.ai_player = AIPlayer(Player.O)
            else:
                self.ai_player = None
            mode_window.destroy()
            self._new_game()
        
        hvh_btn = tk.Button(
            mode_window,
            text="Human vs Human",
            font=("Arial", 12),
            bg="#27AE60",
            fg="white",
            width=20,
            height=2,
            command=lambda: set_mode("hvh")
        )
        hvh_btn.pack(pady=5)
        
        hvai_btn = tk.Button(
            mode_window,
            text="Human vs AI",
            font=("Arial", 12),
            bg="#E67E22",
            fg="white",
            width=20,
            height=2,
            command=lambda: set_mode("hvai")
        )
        hvai_btn.pack(pady=5)
    
    def _cell_clicked(self, row: int, col: int) -> None:
        """
        Handle cell button click.
        
        Args:
            row: Row index of clicked cell
            col: Column index of clicked cell
        """
        # Try to make move
        if self.game.make_move(row, col):
            self._update_board()
            
            # Check if game ended
            if self.game.game_over:
                self._handle_game_end()
            else:
                self._update_status()
                
                # If AI mode and now AI's turn, make AI move
                if self.game_mode == "hvai" and self.game.current_player == Player.O:
                    self.root.after(500, self._make_ai_move)
    
    def _make_ai_move(self) -> None:
        """Execute AI's move."""
        if self.ai_player and not self.game.game_over:
            move = self.ai_player.get_best_move(self.game)
            if move:
                row, col = move
                self.game.make_move(row, col)
                self._update_board()
                
                if self.game.game_over:
                    self._handle_game_end()
                else:
                    self._update_status()
    
    def _update_board(self) -> None:
        """Update button texts and colors to match game state."""
        for row in range(3):
            for col in range(3):
                cell_value = self.game.board[row][col]
                button = self.buttons[row][col]
                
                if cell_value == Player.X:
                    button.config(text="X", fg=self.X_COLOR)
                elif cell_value == Player.O:
                    button.config(text="O", fg=self.O_COLOR)
                else:
                    button.config(text=" ", fg=self.TEXT_COLOR)
    
    def _update_status(self) -> None:
        """Update status label to show current player."""
        if not self.game.game_over:
            player = self.game.current_player.value
            if self.game_mode == "hvai" and self.game.current_player == Player.O:
                self.status_label.config(text="AI is thinking...")
            else:
                self.status_label.config(text=f"Player {player}'s turn")
    
    def _handle_game_end(self) -> None:
        """Handle game end (win or draw)."""
        result_text = self.game.result.value
        self.status_label.config(text=result_text)
        
        # Show result dialog
        self.root.after(100, lambda: messagebox.showinfo("Game Over", result_text))
    
    def _new_game(self) -> None:
        """Reset game to initial state."""
        self.game.reset()
        self._update_board()
        self._update_status()
    
    def _show_about(self) -> None:
        """Show about dialog."""
        about_text = (
            "Tic-Tac-Toe Game\n\n"
            "Features:\n"
            "• Human vs Human mode\n"
            "• Human vs AI mode\n"
            "• Intelligent AI using Minimax algorithm\n\n"
            "How to play:\n"
            "Click on empty cells to place your mark.\n"
            "Get three in a row to win!"
        )
        messagebox.showinfo("About", about_text)
    
    def run(self) -> None:
        """Start the GUI application main loop."""
        self.root.mainloop()
