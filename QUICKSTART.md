# 🚀 Quick Start Guide

Get up and running with Tic-Tac-Toe in under 2 minutes!

## For Users (Just Want to Play)

### 1. Prerequisites Check

```bash
# Verify Python is installed
python3 --version
# Should show Python 3.8 or higher

# Verify Tkinter is installed
python3 -m tkinter
# A small test window should appear
```

### 2. Run the Game

```bash
# Navigate to the src folder
cd src

# Run the game
python3 main.py
```

### 3. Play!

1. Select **Human vs Human** or **Human vs AI** mode
2. Click on cells to place your mark
3. Try to get three in a row!
4. Click "New Game" to play again

---

## For Developers (Want to Test/Modify)

### 1. Setup Environment

```bash
# Create virtual environment (optional but recommended)
python3 -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 2. Install Dev Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Tests

```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=src --cov-report=term-missing
```

### 4. Run the Game

```bash
cd src
python3 main.py
```

---

## Troubleshooting

### "Tkinter not found"
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS
brew install python-tk
```

### "Module not found" errors
```bash
# Make sure you're in the src directory
cd src
python3 main.py
```

---

That's it! Enjoy the game! 🎮
