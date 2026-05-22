# Pet Escape Game

## 1. Project Description

Pet Escape Game is a Python terminal-based grid game. The player can choose to play as either the pet or the owner.

The pet tries to escape until the round limit ends, while the owner tries to catch the pet. The game includes a randomly generated map, obstacles, difficulty levels, turn-based movement, smart computer movement, testing, and result saving.

---

## 2. Libraries Used

This project only uses Python built-in libraries.

- `random`: used for random positions, obstacles, and computer movement.
- `os`: used in the test file for file path checking.
- `tempfile`: used in the test file to safely test result saving.

---

## 3. Files Included

- `game.py`: creates the game map, positions, obstacles, difficulty settings, round limits, and map display.
- `actions.py`: handles valid movement, player movement, computer movement, path distance, and catching logic.
- `main.py`: runs the game, gets user input, controls the game loop, and saves the result.
- `test_game.py`: contains tests for important game functions.
- `game_results.txt`: created automatically after a game finishes to save the result.

---

## 4. Game Rules

The game is played on an `n x n` grid. The player chooses to play as either the pet or the owner.
If the player is the pet, the goal is to avoid the owner until the round limit ends.
If the player is the owner, the goal is to catch the pet before the round limit ends.

The player can move:

```text
up
down
left
right
```

The player cannot move outside the map or into an obstacle. The player also cannot use `stay`.
The owner catches the pet when both characters are in the same position.
The player loses immediately if they move back and forth for three continuous rounds, such as:

```text
left -> right -> left
right -> left -> right
up -> down -> up
down -> up -> down
```

---

## 5. Difficulty Levels

The game has three difficulty levels:

```text
1. Easy
2. Medium
3. Hard
```

Difficulty affects:

- the number of obstacles
- the round limit
- how smart the computer-controlled character is

In harder modes, the computer is more likely to make a smart move.

---

## 6. How to Run the Game

### Step 1: Put all files in the same folder

Make sure these files are in one folder:

```text
game.py
actions.py
main.py
test_game.py
```

### Step 2: Open Terminal or Command Prompt

Go to the project folder. For example:

```bash
cd path/to/your/project/folder
```

### Step 3: Run the game

```bash
python3 main.py
```

### Step 4: Follow the terminal instructions

The game will ask you to:

1. Enter the map size.
2. Choose a difficulty level.
3. Choose your role.
4. Enter a movement direction each round.

---

## 7. How to Run the Tests

Run the test file with:

```bash
python3 test_game.py
```

If all tests pass, the terminal will show messages like:

```text
test_distance passed!
test_valid_position passed!
All tests passed!
```

If a test fails, Python will show an `AssertionError` explaining which test did not pass.

---

## 8. Key Game Logic

The game uses Manhattan distance to measure the distance between the pet and the owner on the grid.

After obstacles are generated, the game checks that a valid path still exists. This prevents the map from becoming impossible to play.

The computer-controlled character can make smarter moves instead of moving completely randomly. If the player is the pet, the computer owner usually tries to move closer. If the player is the owner, the computer pet usually tries to move further away.

---

## 9. Result Saving

When the game ends, the result is saved into `game_results.txt`.

Each result includes:

- player role
- difficulty level
- win or loss result

Example:

```text
Role: Pet, Difficulty: Medium, Result: Win
```

---

## 10. Limitations and Future Improvements

The game currently runs in the terminal, so the interface is simple. A future improvement could be adding a graphical interface.

The computer movement uses simple distance-based logic. It could be improved with more advanced strategies.

The result file only stores outcomes. A future version could include a scoreboard or win/loss statistics.

---

## 11. Notes

No extra packages are required. Recommended commands:

```bash
python3 test_game.py
python3 main.py
```
