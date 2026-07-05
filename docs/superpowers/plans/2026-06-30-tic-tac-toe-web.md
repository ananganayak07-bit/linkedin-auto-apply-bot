# Tic-Tac-Toe Web App Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a small browser-only tic-tac-toe app in `P:\Learning Python\tic-tac-toe-web`.

**Architecture:** The app uses plain HTML, CSS, and JavaScript. `index.html` owns the document structure, `style.css` owns layout and visual states, and `script.js` owns all game state and behavior.

**Tech Stack:** HTML5, CSS3, vanilla JavaScript, browser DevTools for manual verification.

## Global Constraints

- App location: `P:\Learning Python\tic-tac-toe-web`.
- Use plain HTML, CSS, and JavaScript.
- No build tools, package manager, framework, or server are required.
- The app must open directly in a browser.
- Two players play locally on the same device.
- X always starts a new round.
- Scores persist across round resets while the page remains open.

---

## File Structure

- `tic-tac-toe-web/index.html`: Semantic page structure, board buttons, score elements, status text, and reset button.
- `tic-tac-toe-web/style.css`: Responsive layout, board grid, button states, typography, and winning-cell highlight.
- `tic-tac-toe-web/script.js`: Board array, turn state, winner/draw checks, score updates, click handling, and reset behavior.

### Task 1: Static Page Shell

**Files:**
- Create: `tic-tac-toe-web/index.html`
- Create: `tic-tac-toe-web/style.css`
- Create: `tic-tac-toe-web/script.js`

**Interfaces:**
- Produces: DOM elements with IDs `status`, `score-x`, `score-o`, `score-draws`, `board`, and `reset`.
- Produces: Nine board buttons with class `cell` and numeric `data-index` values from `0` to `8`.
- Consumes: none.

- [ ] **Step 1: Create the app folder and files**

Create `tic-tac-toe-web`, then create empty `index.html`, `style.css`, and `script.js`.

- [ ] **Step 2: Write the initial HTML**

Place this in `tic-tac-toe-web/index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Tic-Tac-Toe</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="game" aria-labelledby="game-title">
    <section class="panel">
      <p class="eyebrow">Local two-player game</p>
      <h1 id="game-title">Tic-Tac-Toe</h1>
      <p id="status" class="status" aria-live="polite">X's turn</p>

      <div class="scores" aria-label="Scoreboard">
        <div>
          <span class="score-label">X</span>
          <strong id="score-x">0</strong>
        </div>
        <div>
          <span class="score-label">O</span>
          <strong id="score-o">0</strong>
        </div>
        <div>
          <span class="score-label">Draws</span>
          <strong id="score-draws">0</strong>
        </div>
      </div>

      <div id="board" class="board" aria-label="Tic-tac-toe board">
        <button class="cell" type="button" data-index="0" aria-label="Cell 1"></button>
        <button class="cell" type="button" data-index="1" aria-label="Cell 2"></button>
        <button class="cell" type="button" data-index="2" aria-label="Cell 3"></button>
        <button class="cell" type="button" data-index="3" aria-label="Cell 4"></button>
        <button class="cell" type="button" data-index="4" aria-label="Cell 5"></button>
        <button class="cell" type="button" data-index="5" aria-label="Cell 6"></button>
        <button class="cell" type="button" data-index="6" aria-label="Cell 7"></button>
        <button class="cell" type="button" data-index="7" aria-label="Cell 8"></button>
        <button class="cell" type="button" data-index="8" aria-label="Cell 9"></button>
      </div>

      <button id="reset" class="reset" type="button">Reset round</button>
    </section>
  </main>

  <script src="script.js"></script>
</body>
</html>
```

- [ ] **Step 3: Add temporary visibility styles**

Place this in `tic-tac-toe-web/style.css`:

```css
body {
  margin: 0;
  font-family: Arial, sans-serif;
}
```

- [ ] **Step 4: Add a temporary script marker**

Place this in `tic-tac-toe-web/script.js`:

```javascript
console.log("Tic-tac-toe loaded");
```

- [ ] **Step 5: Verify the shell**

Open `tic-tac-toe-web/index.html` in a browser. Expected: the page shows the title, status, scores, nine empty buttons, and reset button. Browser console shows `Tic-tac-toe loaded`.

### Task 2: Game Logic and DOM Behavior

**Files:**
- Modify: `tic-tac-toe-web/script.js`

**Interfaces:**
- Consumes: DOM elements from Task 1.
- Produces: `window.ticTacToeTestApi` with `getState()`, `playMoves(moves)`, and `resetScores()` for browser-console verification.
- Produces: Click behavior for cells and reset button.

- [ ] **Step 1: Replace `script.js` with game logic**

Place this in `tic-tac-toe-web/script.js`:

```javascript
const WINNING_LINES = [
  [0, 1, 2],
  [3, 4, 5],
  [6, 7, 8],
  [0, 3, 6],
  [1, 4, 7],
  [2, 5, 8],
  [0, 4, 8],
  [2, 4, 6],
];

const boardElement = document.querySelector("#board");
const statusElement = document.querySelector("#status");
const resetButton = document.querySelector("#reset");
const scoreXElement = document.querySelector("#score-x");
const scoreOElement = document.querySelector("#score-o");
const scoreDrawsElement = document.querySelector("#score-draws");
const cells = Array.from(document.querySelectorAll(".cell"));

let board = Array(9).fill("");
let currentPlayer = "X";
let gameOver = false;
let scores = {
  X: 0,
  O: 0,
  draws: 0,
};

function getWinningLine() {
  return WINNING_LINES.find(([a, b, c]) => {
    return board[a] && board[a] === board[b] && board[a] === board[c];
  });
}

function updateStatus(message) {
  statusElement.textContent = message;
}

function updateScores() {
  scoreXElement.textContent = scores.X;
  scoreOElement.textContent = scores.O;
  scoreDrawsElement.textContent = scores.draws;
}

function renderBoard(winningLine = []) {
  cells.forEach((cell, index) => {
    cell.textContent = board[index];
    cell.disabled = gameOver || Boolean(board[index]);
    cell.classList.toggle("is-winning", winningLine.includes(index));
    cell.setAttribute("aria-label", board[index] ? `Cell ${index + 1}: ${board[index]}` : `Cell ${index + 1}`);
  });
}

function finishTurn() {
  const winningLine = getWinningLine();

  if (winningLine) {
    gameOver = true;
    scores[currentPlayer] += 1;
    updateStatus(`${currentPlayer} wins!`);
    updateScores();
    renderBoard(winningLine);
    return;
  }

  if (board.every(Boolean)) {
    gameOver = true;
    scores.draws += 1;
    updateStatus("It's a draw.");
    updateScores();
    renderBoard();
    return;
  }

  currentPlayer = currentPlayer === "X" ? "O" : "X";
  updateStatus(`${currentPlayer}'s turn`);
  renderBoard();
}

function playMove(index) {
  if (gameOver || board[index]) {
    return false;
  }

  board[index] = currentPlayer;
  finishTurn();
  return true;
}

function resetRound() {
  board = Array(9).fill("");
  currentPlayer = "X";
  gameOver = false;
  updateStatus("X's turn");
  renderBoard();
}

boardElement.addEventListener("click", (event) => {
  const cell = event.target.closest(".cell");

  if (!cell) {
    return;
  }

  playMove(Number(cell.dataset.index));
});

resetButton.addEventListener("click", resetRound);

window.ticTacToeTestApi = {
  getState() {
    return {
      board: [...board],
      currentPlayer,
      gameOver,
      scores: { ...scores },
      status: statusElement.textContent,
    };
  },
  playMoves(moves) {
    resetRound();
    moves.forEach(playMove);
    return this.getState();
  },
  resetScores() {
    scores = { X: 0, O: 0, draws: 0 };
    updateScores();
    resetRound();
    return this.getState();
  },
};

updateScores();
resetRound();
```

- [ ] **Step 2: Verify X win in browser console**

Run this in DevTools:

```javascript
ticTacToeTestApi.resetScores();
ticTacToeTestApi.playMoves([0, 3, 1, 4, 2]);
```

Expected returned state includes:

```javascript
{
  gameOver: true,
  scores: { X: 1, O: 0, draws: 0 },
  status: "X wins!"
}
```

- [ ] **Step 3: Verify O win in browser console**

Run this in DevTools:

```javascript
ticTacToeTestApi.resetScores();
ticTacToeTestApi.playMoves([0, 3, 1, 4, 8, 5]);
```

Expected returned state includes:

```javascript
{
  gameOver: true,
  scores: { X: 0, O: 1, draws: 0 },
  status: "O wins!"
}
```

- [ ] **Step 4: Verify draw in browser console**

Run this in DevTools:

```javascript
ticTacToeTestApi.resetScores();
ticTacToeTestApi.playMoves([0, 1, 2, 4, 3, 5, 7, 6, 8]);
```

Expected returned state includes:

```javascript
{
  gameOver: true,
  scores: { X: 0, O: 0, draws: 1 },
  status: "It's a draw."
}
```

- [ ] **Step 5: Verify invalid moves are ignored**

Run this in DevTools:

```javascript
ticTacToeTestApi.resetScores();
ticTacToeTestApi.playMoves([0, 0]);
```

Expected returned state includes `board[0] === "X"` and `currentPlayer === "O"` because the second click on the occupied cell is ignored.

### Task 3: Final Styling and Manual Verification

**Files:**
- Modify: `tic-tac-toe-web/style.css`

**Interfaces:**
- Consumes: HTML classes and IDs from Task 1.
- Consumes: `.is-winning` class from Task 2.
- Produces: polished responsive game UI.

- [ ] **Step 1: Replace `style.css` with final styling**

Place this in `tic-tac-toe-web/style.css`:

```css
:root {
  color-scheme: light;
  --bg: #f4f7fb;
  --panel: #ffffff;
  --ink: #172033;
  --muted: #5f6b7a;
  --line: #cfd8e3;
  --accent: #168a72;
  --accent-dark: #0f6f5d;
  --win: #f6c85f;
  --cell: #eef3f8;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100vh;
  font-family: Arial, Helvetica, sans-serif;
  background: var(--bg);
  color: var(--ink);
}

button {
  font: inherit;
}

.game {
  min-height: 100vh;
  display: grid;
  place-items: center;
  padding: 24px;
}

.panel {
  width: min(100%, 420px);
  padding: 28px;
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  box-shadow: 0 18px 48px rgba(23, 32, 51, 0.12);
}

.eyebrow {
  margin: 0 0 8px;
  color: var(--accent-dark);
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0;
}

h1 {
  margin: 0;
  font-size: 2.25rem;
  line-height: 1.1;
}

.status {
  min-height: 1.5rem;
  margin: 14px 0 18px;
  color: var(--muted);
  font-size: 1.05rem;
  font-weight: 700;
}

.scores {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 18px;
}

.scores > div {
  padding: 10px;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: #fbfcfe;
  text-align: center;
}

.score-label {
  display: block;
  margin-bottom: 4px;
  color: var(--muted);
  font-size: 0.8rem;
}

.scores strong {
  font-size: 1.35rem;
}

.board {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  aspect-ratio: 1;
}

.cell {
  width: 100%;
  aspect-ratio: 1;
  border: 2px solid var(--line);
  border-radius: 8px;
  background: var(--cell);
  color: var(--ink);
  cursor: pointer;
  font-size: clamp(2.25rem, 18vw, 4.5rem);
  font-weight: 800;
  line-height: 1;
}

.cell:hover:not(:disabled),
.cell:focus-visible {
  border-color: var(--accent);
  outline: 3px solid rgba(22, 138, 114, 0.18);
}

.cell:disabled {
  cursor: default;
}

.cell.is-winning {
  border-color: #c89319;
  background: var(--win);
}

.reset {
  width: 100%;
  margin-top: 18px;
  padding: 12px 16px;
  border: 0;
  border-radius: 8px;
  background: var(--accent);
  color: #ffffff;
  cursor: pointer;
  font-weight: 800;
}

.reset:hover,
.reset:focus-visible {
  background: var(--accent-dark);
  outline: 3px solid rgba(22, 138, 114, 0.2);
}

@media (max-width: 420px) {
  .game {
    padding: 14px;
  }

  .panel {
    padding: 20px;
  }

  h1 {
    font-size: 1.9rem;
  }
}
```

- [ ] **Step 2: Manually verify the complete app**

Open `tic-tac-toe-web/index.html` in a browser and verify:

- X can win.
- O can win.
- A draw is detected.
- Occupied cells cannot be changed.
- No moves are accepted after a win or draw.
- Reset clears the board and keeps scores.
- The layout remains usable on a narrow mobile-sized viewport.

- [ ] **Step 3: Final file check**

Confirm the final app contains exactly these implementation files:

```text
tic-tac-toe-web/
  index.html
  style.css
  script.js
```

Expected: no package files, framework files, or build artifacts are required.
