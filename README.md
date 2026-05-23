# Pet Escape Game

A simple grid game where the player can either escape as the pet or catch the pet as the owner. The project includes both a Python terminal version and a browser-based HTML version.

## Libraries Used

Only Python built-in libraries are used:

- `random`
- `tempfile`
- `os`

The web version uses only HTML, CSS, and JavaScript. No external libraries are required.

## Project Files

| File | Purpose |
|---|---|
| `main.py` | Runs the Python terminal game and demo mode |
| `game.py` | Creates the map, obstacles, difficulty, and path checking |
| `actions.py` | Handles player movement, computer movement, and catching logic |
| `score.py` | Calculates scores and saves results |
| `test_game.py` | Contains assert-based tests |
| `game_results.txt` | Stores the best result for each player name |
| `web_game.html` | Provides the browser-based version of the game |

## Main Features

- Random playable map generation
- Obstacles with path checking
- Three difficulty levels
- Smart computer movement
- Demo mode with a fixed map
- Score calculation and result saving
- Top 3 scoreboard
- Assert-based testing
- Browser-based web version

## Difficulty

| Difficulty | Obstacles | Smart Move Chance | Base Score |
|---|---:|---:|---:|
| Easy | n | 70% | 50 |
| Medium | n + 2 | 85% | 70 |
| Hard | n * 2 | 100% | 100 |

The round limit is calculated from the shortest path, role, and difficulty.

## Rules

- The player cannot move outside the map.
- The player cannot stay in the same position.
- Moving back and forth for three continuous rounds causes an immediate loss.
- In the Python version, moving into an obstacle is an invalid move.
- In the web version, hitting an obstacle makes the player stay in place, but the round still increases.

Example of repeated movement loss:

```text
left -> right -> left
up -> down -> up
```

## How to Play

The player chooses:

1. map size
2. difficulty
3. role: Pet or Owner

Goals:

- **Pet**: avoid the owner until the final round.
- **Owner**: catch the pet before the final round.

Move with:

```text
up / down / left / right
```

Symbols:

```text
🐱 Pet
🧑 Owner
🪨 Obstacle
⬜ Empty space
```

## How to Run

Put all files in the same folder.

Run the Python terminal version:

```bash
python3 main.py
```

On Windows:

```bash
python main.py
```

Run the web version:

```text
Open web_game.html in a web browser.
```

Run tests:

```bash
python3 test_game.py
```

On Windows:

```bash
python test_game.py
```

If successful, the tests print:

```text
All tests passed!
```

## Result Saving

In the Python version, results are saved in `game_results.txt`.

In the web version, results are saved in the browser's local storage.

If the same player name is used again, only the better score is kept.

The game displays the top 3 scores after each game.
