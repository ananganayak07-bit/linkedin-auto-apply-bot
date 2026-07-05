# Tic-Tac-Toe Web App Design

## Goal

Build a small browser-only tic-tac-toe app in `P:\Learning Python\tic-tac-toe-web`.
The app should be easy to open directly in a browser and should use plain HTML,
CSS, and JavaScript so the structure is clear for learning.

## Approach

Use three files:

- `index.html` for page structure.
- `style.css` for layout, board styling, responsive behavior, and visual states.
- `script.js` for game state, turn handling, win detection, draw detection, score
  tracking, and reset behavior.

No build tools, package manager, framework, or server are required.

## User Experience

The first screen shows the complete playable game:

- A centered 3x3 board.
- A status line showing whose turn it is or the game result.
- Score counters for X wins, O wins, and draws.
- A reset button for starting the next round.

Two players play locally on the same device. X always starts a new round.

## Game Rules

The game stores the board as a 9-item array. Empty cells can be clicked once.
After each move, the app checks the eight standard winning combinations. If a
player wins, the app highlights the winning cells, updates the status text, adds
to that player's score, and blocks further moves. If all cells are filled with no
winner, the app records a draw and blocks further moves.

The reset button clears the board and status for a new round while preserving the
score counters.

## Error Handling

Invalid moves are ignored:

- Clicking an occupied cell does nothing.
- Clicking after a win or draw does nothing until reset.

The app does not need network, storage, or backend error handling.

## Testing

Manual verification is enough for this small app:

- X can win.
- O can win.
- A draw is detected.
- Occupied cells cannot be changed.
- No moves are accepted after a win or draw.
- Reset clears the board and keeps scores.
- The layout remains usable on a narrow mobile-sized viewport.
