# 🎮 Tic-Tac-Toe - Demo Gameplay Guide

This guide demonstrates how to play the Tic-Tac-Toe game with visual examples and step-by-step instructions.

---

## 🚀 Starting the Game

### Step 1: Launch the Application

```bash
cd src
python3 main.py
```

### Step 2: Main Window Appears

When you launch the game, you'll see:

```
┌─────────────────────────────────────────┐
│  Tic-Tac-Toe                       [×]  │
├─────────────────────────────────────────┤
│  Game    Help                           │
├─────────────────────────────────────────┤
│                                         │
│         Player X's turn                 │
│                                         │
│     ┌─────┬─────┬─────┐                │
│     │     │     │     │                 │
│     │     │     │     │                 │
│     ├─────┼─────┼─────┤                │
│     │     │     │     │                 │
│     │     │     │     │                 │
│     ├─────┼─────┼─────┤                │
│     │     │     │     │                 │
│     │     │     │     │                 │
│     └─────┴─────┴─────┘                │
│                                         │
│   [New Game]  [Change Mode]            │
│                                         │
└─────────────────────────────────────────┘
```

### Step 3: Select Game Mode

A dialog box appears asking you to choose:

```
┌──────────────────────────────┐
│  Select Game Mode            │
├──────────────────────────────┤
│                              │
│   Choose Game Mode:          │
│                              │
│   ┌────────────────────────┐ │
│   │  Human vs Human        │ │
│   └────────────────────────┘ │
│                              │
│   ┌────────────────────────┐ │
│   │  Human vs AI           │ │
│   └────────────────────────┘ │
│                              │
└──────────────────────────────┘
```

---

## 🎯 Demo 1: Human vs Human Mode

### Turn 1: Player X's Move

Click on the top-left cell:

```
Player X's turn

┌─────┬─────┬─────┐
│  X  │     │     │  ← Player X clicked here
├─────┼─────┼─────┤
│     │     │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 2: Player O's Move

Now it's Player O's turn. Click on the center:

```
Player O's turn

┌─────┬─────┬─────┐
│  X  │     │     │
├─────┼─────┼─────┤
│     │  O  │     │  ← Player O clicked here
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 3: Player X's Move

Player X clicks top-middle:

```
Player X's turn

┌─────┬─────┬─────┐
│  X  │  X  │     │  ← Player X clicked here
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 4: Player O's Move

Player O clicks bottom-left to block:

```
Player O's turn

┌─────┬─────┬─────┐
│  X  │  X  │     │
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│  O  │     │     │  ← Player O clicked here
└─────┴─────┴─────┘
```

### Turn 5: Player X Wins! 🎉

Player X completes the top row:

```
X wins!

┌─────┬─────┬─────┐
│  X  │  X  │  X  │  ← Three in a row! 🏆
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│  O  │     │     │
└─────┴─────┴─────┘
```

**Result Dialog Appears:**
```
┌──────────────────┐
│  Game Over       │
├──────────────────┤
│                  │
│   X wins! 🎉     │
│                  │
│      [OK]        │
└──────────────────┘
```

---

## 🤖 Demo 2: Human vs AI Mode

### Initial Setup

Select "Human vs AI" mode. You play as **X**, AI plays as **O**.

### Turn 1: Human (X) Opens

You click on top-left corner:

```
Player X's turn

┌─────┬─────┬─────┐
│  X  │     │     │  ← You clicked here
├─────┼─────┼─────┤
│     │     │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 2: AI (O) Responds

AI thinks for 0.5 seconds, then plays center (optimal move):

```
AI is thinking...

┌─────┬─────┬─────┐
│  X  │     │     │
├─────┼─────┼─────┤
│     │  O  │     │  ← AI chose center (best strategy)
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 3: Human Continues

You play top-right:

```
Player X's turn

┌─────┬─────┬─────┐
│  X  │     │  X  │  ← You clicked here
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 4: AI Blocks Your Win!

AI detects you can win with top-middle and blocks:

```
AI is thinking...

┌─────┬─────┬─────┐
│  X  │  O  │  X  │  ← AI blocked your winning move!
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘
```

### Turn 5: Game Continues

You play bottom-left:

```
Player X's turn

┌─────┬─────┬─────┐
│  X  │  O  │  X  │
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│  X  │     │     │  ← You clicked here
└─────┴─────┴─────┘
```

### Turn 6: AI Sees Winning Move!

AI can complete vertical column and win:

```
O wins!

┌─────┬─────┬─────┐
│  X  │  O  │  X  │
├─────┼─────┼─────┤
│     │  O  │     │
├─────┼─────┼─────┤
│  X  │  O  │     │  ← AI completed the middle column! 🤖
└─────┴─────┴─────┘
```

**Result Dialog:**
```
┌──────────────────┐
│  Game Over       │
├──────────────────┤
│                  │
│   O wins! 🤖     │
│  (AI Victory)    │
│                  │
│      [OK]        │
└──────────────────┘
```

---

## 🤝 Demo 3: Draw Game

Sometimes, with perfect play, games end in a draw:

### Final Board State

```
It's a draw!

┌─────┬─────┬─────┐
│  X  │  O  │  X  │
├─────┼─────┼─────┤
│  O  │  X  │  O  │
├─────┼─────┼─────┤
│  O  │  X  │  X  │
└─────┴─────┴─────┘

No more moves available!
```

**Result Dialog:**
```
┌──────────────────┐
│  Game Over       │
├──────────────────┤
│                  │
│  It's a draw! 🤝 │
│                  │
│      [OK]        │
└──────────────────┘
```

---

## 🏆 All Winning Patterns

The game detects 8 possible winning patterns:

### 1. Horizontal Wins (3 patterns)

```
Top Row Win          Middle Row Win       Bottom Row Win
┌─────┬─────┬─────┐  ┌─────┬─────┬─────┐  ┌─────┬─────┬─────┐
│  X  │  X  │  X  │  │  O  │     │  X  │  │  X  │  O  │     │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│  O  │  O  │     │  │  O  │  O  │  O  │  │  X  │  O  │  X  │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│     │     │     │  │  X  │  X  │     │  │  X  │  X  │  X  │
└─────┴─────┴─────┘  └─────┴─────┴─────┘  └─────┴─────┴─────┘
```

### 2. Vertical Wins (3 patterns)

```
Left Col Win         Middle Col Win       Right Col Win
┌─────┬─────┬─────┐  ┌─────┬─────┬─────┐  ┌─────┬─────┬─────┐
│  X  │  O  │     │  │  O  │  X  │     │  │     │  O  │  X  │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│  X  │  O  │     │  │  O  │  X  │  O  │  │  O  │     │  X  │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│  X  │     │  O  │  │     │  X  │  O  │  │  O  │     │  X  │
└─────┴─────┴─────┘  └─────┴─────┴─────┘  └─────┴─────┴─────┘
```

### 3. Diagonal Wins (2 patterns)

```
Main Diagonal        Anti-Diagonal
(Top-Left to         (Top-Right to
 Bottom-Right)        Bottom-Left)
┌─────┬─────┬─────┐  ┌─────┬─────┬─────┐
│  X  │  O  │     │  │  O  │     │  X  │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│  O  │  X  │     │  │  O  │  X  │  O  │
├─────┼─────┼─────┤  ├─────┼─────┼─────┤
│     │  O  │  X  │  │  X  │  O  │  O  │
└─────┴─────┴─────┘  └─────┴─────┴─────┘
```

---

## 🎮 Interactive Features Demo

### Menu System

**Game Menu:**
```
┌─────────────────────┐
│ Game                │
├─────────────────────┤
│ New Game            │  ← Reset board
│ Change Mode         │  ← Switch H-v-H / H-v-AI
│ ─────────────────── │
│ Exit                │  ← Close application
└─────────────────────┘
```

**Help Menu:**
```
┌─────────────────────┐
│ Help                │
├─────────────────────┤
│ About               │  ← Game info & instructions
└─────────────────────┘
```

### About Dialog

Clicking Help → About shows:

```
┌───────────────────────────────────┐
│  About                            │
├───────────────────────────────────┤
│                                   │
│  Tic-Tac-Toe Game                │
│                                   │
│  Features:                        │
│  • Human vs Human mode            │
│  • Human vs AI mode               │
│  • Intelligent AI using           │
│    Minimax algorithm              │
│                                   │
│  How to play:                     │
│  Click on empty cells to place    │
│  your mark. Get three in a row    │
│  to win!                          │
│                                   │
│           [OK]                    │
└───────────────────────────────────┘
```

### Color Scheme

The game uses color-coding for clarity:

- **X marks**: Red (#E74C3C) - Easily distinguishable
- **O marks**: Blue (#3498DB) - Clear contrast
- **Background**: Dark theme (#2C3E50) - Easy on eyes
- **Buttons**: Gray (#34495E) - Clean, modern look
- **Status text**: White (#ECF0F1) - High readability

---

## 🧠 AI Behavior Examples

### Example 1: AI Takes Winning Move

```
Before AI Move:          After AI Move:
┌─────┬─────┬─────┐      ┌─────┬─────┬─────┐
│  O  │  O  │     │  →   │  O  │  O  │  O  │  ✅ AI wins!
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│  X  │  X  │     │      │  X  │  X  │     │
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│     │     │     │      │     │     │     │
└─────┴─────┴─────┘      └─────┴─────┴─────┘
```

### Example 2: AI Blocks Human Win

```
Before AI Move:          After AI Move:
┌─────┬─────┬─────┐      ┌─────┬─────┬─────┐
│  X  │  X  │     │  →   │  X  │  X  │  O  │  ✅ Blocked!
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│  O  │     │     │      │  O  │     │     │
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│     │     │     │      │     │     │     │
└─────┴─────┴─────┘      └─────┴─────┴─────┘
```

### Example 3: AI Creates Fork (Multiple Win Paths)

```
Before AI Move:          After AI Move:
┌─────┬─────┬─────┐      ┌─────┬─────┬─────┐
│  O  │     │     │  →   │  O  │     │  O  │  ✅ Two winning paths!
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│     │  O  │     │      │     │  O  │     │   (diagonal + row)
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│  X  │     │  X  │      │  X  │     │  X  │
└─────┴─────┴─────┘      └─────┴─────┴─────┘
```

---

## ⚠️ Invalid Move Examples

The game prevents invalid moves:

### 1. Cell Already Occupied

```
Attempting to click on occupied cell:

┌─────┬─────┬─────┐
│  X  │     │     │  ← Clicking here does nothing
├─────┼─────┼─────┤    (already occupied by X)
│     │     │     │
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘

Status: "Invalid move - cell occupied"
```

### 2. Game Already Over

```
After game ends, clicking does nothing:

X wins!
┌─────┬─────┬─────┐
│  X  │  X  │  X  │  ← Game over - no more moves
├─────┼─────┼─────┤
│  O  │  O  │     │  ← Click here does nothing
├─────┼─────┼─────┤
│     │     │     │
└─────┴─────┴─────┘

Status: "Game over - X wins!"
```

---

## 🎯 Pro Tips for Playing

### 1. **Opening Strategy**
- **Best first move**: Center or corner
- **Avoid edges** on first move (weak strategically)

### 2. **Against AI**
- AI plays perfectly - force a draw!
- Watch for AI setting up forks (two ways to win)
- Block diagonal threats early

### 3. **Human vs Human**
- First player (X) has slight advantage
- Control the center if possible
- Create forks to guarantee wins

### 4. **Perfect Play = Draw**
- If both players play optimally, game always draws
- AI always plays optimally, so you can't beat it!
- Challenge: Can you force a draw every time?

---

## 🔄 Reset and Replay

### Starting a New Game

Click the **"New Game"** button to reset:

```
Before New Game:         After New Game:
┌─────┬─────┬─────┐      ┌─────┬─────┬─────┐
│  X  │  O  │  X  │  →   │     │     │     │
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│  O  │  X  │     │      │     │     │     │
├─────┼─────┼─────┤      ├─────┼─────┼─────┤
│     │     │     │      │     │     │     │
└─────┴─────┴─────┘      └─────┴─────┴─────┘

Status: "X wins!" → "Player X's turn"
```

### Switching Game Modes

Click **"Change Mode"** to switch between modes:
- Game state resets
- Choose new mode from dialog
- Board clears automatically

---

## 📸 Real Gameplay Screenshots

### Actual Game Window (Human vs AI)

```
┌──────────────────────────────────────────────┐
│  Tic-Tac-Toe                            [_][□][×] │
├──────────────────────────────────────────────┤
│  Game    Help                                │
├──────────────────────────────────────────────┤
│                                              │
│              Player X's turn                 │
│                                              │
│           ┌───────┬───────┬───────┐         │
│           │       │       │       │         │
│           │   X   │       │       │         │
│           │       │       │       │         │
│           ├───────┼───────┼───────┤         │
│           │       │       │       │         │
│           │       │   O   │       │         │
│           │       │       │       │         │
│           ├───────┼───────┼───────┤         │
│           │       │       │       │         │
│           │       │       │       │         │
│           │       │       │       │         │
│           └───────┴───────┴───────┘         │
│                                              │
│     ┌──────────────┐  ┌──────────────┐     │
│     │  New Game    │  │ Change Mode  │     │
│     └──────────────┘  └──────────────┘     │
│                                              │
└──────────────────────────────────────────────┘
```

---

## 🎬 Complete Game Walkthrough Video Script

**[Start]**
1. Launch application → Mode selection appears
2. Select "Human vs AI"
3. Board appears, empty
4. Human clicks center → X appears
5. AI thinks (0.5s) → O appears in corner
6. Human clicks another cell → X appears
7. AI blocks → O appears
8. Continue until win/draw
9. Result dialog appears
10. Click "New Game" to play again

**[End]**

---

## 🆘 Common Questions

### Q: How do I know whose turn it is?
**A:** Check the status label above the board:
- "Player X's turn" = Your turn (if you're X)
- "AI is thinking..." = AI is calculating move

### Q: Can I undo a move?
**A:** No, but you can click "New Game" to start over.

### Q: Can I beat the AI?
**A:** No! The AI uses perfect play (Minimax algorithm). Best you can do is draw.

### Q: What if I click the same cell twice?
**A:** The game ignores invalid moves. Nothing happens.

### Q: How do I change from Human vs AI to Human vs Human?
**A:** Click "Change Mode" button or menu: Game → Change Mode

---

## 🏁 Quick Reference

| Action | Result |
|--------|--------|
| Click empty cell | Place your mark (X or O) |
| Click occupied cell | Nothing happens (invalid) |
| Click "New Game" | Reset board, same mode |
| Click "Change Mode" | Reset board, choose new mode |
| Get 3 in a row | You win! 🏆 |
| Board full, no winner | Draw! 🤝 |
| Menu → Game → Exit | Close application |
| Menu → Help → About | Show game info |

---

## 🎉 Enjoy the Game!

Now you know everything about playing Tic-Tac-Toe! 

**Challenge yourself:**
- Can you force a draw against the AI every time?
- Can you beat your friend in Human vs Human mode?
- Can you win in the fewest moves possible?

**Have fun playing!** 🎮

---

**Note**: This demo uses ASCII art to represent the GUI. The actual game has a beautiful graphical interface with colored marks, modern buttons, and smooth animations!
