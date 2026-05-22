# Pet Escape Game

## Project Description

Pet Escape Game is a Python terminal-based grid game. The player can choose to play as either the pet or the owner.

- If the player chooses **Pet**, the goal is to avoid the owner until the round limit ends.
- If the player chooses **Owner**, the goal is to catch the pet before the round limit ends.

The game includes a random playable map, obstacles, three difficulty levels, smart computer movement, score saving, a top 3 scoreboard, and assert-based testing.

---

## Libraries Used

This project only uses Python built-in libraries.

- `random`: used for random positions, obstacles, and computer movement.
- `os`: used in the test file for temporary file paths.
- `tempfile`: used in the test file to test result saving safely.

---

## Files Included

- `main.py`: runs the main game loop and handles user input.
- `game.py`: creates the map, obstacles, positions, path checking, and round limits.
- `actions.py`: handles player movement, computer movement, and catching logic.
- `score.py`: calculates scores, saves results, and displays the top 3 scoreboard.
- `test_game.py`: contains assert-based tests.
- `game_results.txt`: created automatically after a game finishes.

---

## Game Rules

The game is played on an `n x n` grid.

```text
🐱  Pet
🧑  Owner
🪨  Obstacle
⬜  Empty space
```

The player can move one step each round:

```text
up / down / left / right
```

The player cannot move outside the map, move into an obstacle, or choose `stay`.

The owner catches the pet when both characters are on the same position.

The player also loses immediately if they move back and forth for three continuous rounds, such as:

```text
left -> right -> left
up -> down -> up
```

---

## Difficulty Levels

The game has three difficulty levels:

```text
1. Easy
2. Medium
3. Hard
```

Difficulty affects the number of obstacles, the number of rounds, the computer movement, and the winning base score.

---

## Main Features

### 1. Random playable map

The map is randomly generated with obstacles. The program checks that there is still a valid path between the pet and the owner, so the game will not start with an impossible map.

### 2. Smart computer movement

The computer is not fully random. It uses path distance to make a simple decision:

- the owner usually moves closer to the pet
- the pet usually moves further away from the owner

### 3. Score and top 3 scoreboard

After each game, the program calculates a score and saves the result into `game_results.txt`.

Winning base scores:

```text
Easy: 50 points
Medium: 70 points
Hard: 100 points
```

The result file is saved in a table format, and the game displays only the top 3 scores after each game.

### 4. Testing

The project includes assert-based tests for movement, valid positions, catching, path checking, score calculation, result saving, and scoreboard ordering.

---

## How to Run the Game

Put all files in the same folder:

```text
main.py
game.py
actions.py
score.py
test_game.py
```

Open Terminal or Command Prompt and go to the project folder:

```bash
cd path/to/your/project/folder
```

Run the game:

```bash
python3 main.py
```

On Windows, use:

```bash
python main.py
```

Then follow the instructions in the terminal.

---

## How to Run the Tests

Run:

```bash
python3 test_game.py
```

On Windows, use:

```bash
python test_game.py
```

If all tests pass, the terminal will show:

```text
All tests passed!
```

---

## Limitations and Future Improvements

The game currently runs in the terminal, so the interface is simple. In the future, it could be improved with a graphical interface and more advanced computer strategies.
