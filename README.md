# AI-Powered Tic Tac Toe Game

An unbeatable Tic Tac Toe game built with Python and Tkinter, featuring an AI opponent powered by the Minimax algorithm.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- **Unbeatable AI**: Uses the Minimax algorithm to make optimal moves
- **Clean GUI**: Intuitive interface built with Tkinter
- **Visual Feedback**: Color-coded moves (Blue for player, Red for AI)
- **Game State Detection**: Automatically detects wins, losses, and draws
- **Instant Reset**: Start a new game anytime with the "New Game" button

## How It Works

### Minimax Algorithm

The AI uses the Minimax algorithm, a decision-making algorithm that:
- Explores all possible game states recursively
- Assumes both players play optimally
- Assigns scores to terminal states (win: +10, loss: -10, draw: 0)
- Maximizes AI's score while minimizing the player's score
- Includes depth factor to prefer shorter paths to victory

This makes the AI theoretically unbeatable - the best outcome a player can achieve is a draw!

## Installation

### Prerequisites

- Python 3.7 or higher
- Tkinter (usually comes pre-installed with Python)

### Verify Tkinter Installation

```bash
python -m tkinter
```

If a small window appears, Tkinter is installed correctly.

### Install Tkinter (if needed)

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**Fedora:**
```bash
sudo dnf install python3-tkinter
```

**macOS:**
Tkinter comes pre-installed with Python from python.org

**Windows:**
Tkinter comes pre-installed with Python from python.org

## Usage

1. **Clone or download the repository**

2. **Run the game:**
```bash
python tictactoe.py
```

3. **Play the game:**
   - You are **X** (Blue) and move first
   - Click any empty cell to make your move
   - The AI plays as **O** (Red) and responds automatically
   - Try to get three in a row (horizontally, vertically, or diagonally)

4. **Start a new game:**
   - Click the "New Game" button at any time to reset the board

## Game Rules

- Players take turns placing their marks (X or O) on a 3x3 grid
- The first player to get three marks in a row (horizontal, vertical, or diagonal) wins
- If all 9 cells are filled without a winner, the game is a draw
- You cannot place a mark on an already occupied cell

## Code Structure

```
tictactoe.py
├── TicTacToe Class
│   ├── __init__()          # Initialize game state
│   ├── create_widgets()    # Build GUI components
│   ├── make_move()         # Handle player moves
│   ├── get_best_move()     # Find optimal AI move
│   ├── minimax()           # Minimax algorithm implementation
│   ├── check_winner()      # Check for winning condition
│   ├── is_board_full()     # Check for draw
│   ├── end_game()          # Handle game over
│   └── reset_game()        # Reset board for new game
```

## Algorithm Explanation

### Minimax Pseudocode

```
function minimax(board, depth, isMaximizing):
    if AI wins: return +10 - depth
    if Player wins: return -10 + depth
    if draw: return 0
    
    if isMaximizing (AI's turn):
        bestScore = -infinity
        for each empty cell:
            place AI mark
            score = minimax(board, depth+1, false)
            remove mark
            bestScore = max(score, bestScore)
        return bestScore
    else (Player's turn):
        bestScore = +infinity
        for each empty cell:
            place Player mark
            score = minimax(board, depth+1, true)
            remove mark
            bestScore = min(score, bestScore)
        return bestScore
```

The depth factor ensures the AI prefers faster wins and slower losses.

## Screenshots

**Game in Progress:**
- Clean, modern interface
- Large, clickable buttons
- Clear status messages

**Game States:**
- Player's turn indicator
- AI thinking notification
- Win/Loss/Draw messages

## Tips for Playing

1. **Go First**: You move first, which gives you a slight advantage
2. **Take the Center**: The center position is strategically strong
3. **Block the AI**: Watch for potential AI winning moves
4. **Aim for a Draw**: Since the AI is unbeatable, a draw is a great result!

## Customization

You can customize the game by modifying:

- **Colors**: Change `fg` colors in button configurations
- **Board Size**: Modify the 3x3 grid (requires algorithm adjustments)
- **Difficulty**: Remove depth factor from minimax for a slightly weaker AI
- **Player Turn**: Change who goes first by modifying `self.current_player`

## Technical Details

- **Language**: Python 3.7+
- **GUI Framework**: Tkinter
- **Algorithm**: Minimax with depth optimization
- **Time Complexity**: O(9!) worst case for first move, decreases as game progresses
- **Space Complexity**: O(n) where n is maximum recursion depth (9 moves max)

## Contributi
