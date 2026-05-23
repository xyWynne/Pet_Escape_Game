from game import Game
from actions import GameActions
from score import save_result, calculate_score, read_scores
from main import make_demo_game
import tempfile
import os


def make_game(player_role="pet"):
    game = Game(5, "1", player_role, test_mode=True)
    game.pet_position = (0, 0)
    game.owner_position = (4, 4)
    game.obstacles = [(2, 2)]
    game.player_moves = []
    game.current_round = 1
    game.total_rounds = 10

    return game



def test_difficulty():
    easy_game = Game(5, "1", "pet", test_mode=True)
    medium_game = Game(5, "2", "pet", test_mode=True)
    hard_game = Game(5, "3", "pet", test_mode=True)

    assert easy_game.obstacle_num == 5, "Failed: easy should use n obstacles"
    assert medium_game.obstacle_num == 7, "Failed: medium should use n + 2 obstacles"
    assert hard_game.obstacle_num == 10, "Failed: hard should use n * 2 obstacles"

    assert easy_game.smart_chance == 70, "Failed: easy smart chance should be 70"
    assert medium_game.smart_chance == 85, "Failed: medium smart chance should be 85"
    assert hard_game.smart_chance == 100, "Failed: hard smart chance should be 100"

    print("test_difficulty_settings passed!")



def test_round():
    pet_game = Game(5, "3", "pet", test_mode=True)
    owner_game = Game(5, "3", "owner", test_mode=True)

    assert pet_game.total_rounds == pet_game.path_length() + 7, "Failed: hard pet mode should give path + 7 rounds"
    assert owner_game.total_rounds == owner_game.path_length() + 3, "Failed: hard owner mode should give path + 3 rounds"

    print("test_round_settings passed!")


def test_demo():
    game = make_demo_game()

    assert game.n == 5, "Failed: demo map size should be 5"
    assert game.difficulty == "2", "Failed: demo difficulty should be medium"
    assert game.player_role == "pet", "Failed: demo player role should be pet"
    assert game.has_path() == True, "Failed: demo map should be playable"

    print("test_demo_game passed!")


def test_create_map():
    game = make_game()
    grid = game.create_map()

    assert grid[0][0] == game.pet, "Failed: map should show the pet"
    assert grid[4][4] == game.owner, "Failed: map should show the owner"
    assert grid[2][2] == game.obstacle, "Failed: map should show the obstacle"

    print("test_create_map passed!")

def test_distance():
    game = make_game()

    assert game.distance((0, 0), (2, 3)) == 5, "Failed: distance should be 5"
    assert game.distance((1, 1), (1, 1)) == 0, "Failed: same position distance should be 0"
    assert game.distance((4, 4), (0, 0)) == 8, "Failed: distance should be 8"

    print("test_distance passed!")


def test_valid_position():
    game = make_game()
    actions = GameActions(game)

    assert actions.is_valid((0, 0)) == True, "Failed: (0, 0) should be valid"
    assert actions.is_valid((4, 4)) == True, "Failed: (4, 4) should be valid"

    assert actions.is_valid((-1, 0)) == False, "Failed: (-1, 0) should be invalid"
    assert actions.is_valid((0, -1)) == False, "Failed: (0, -1) should be invalid"
    assert actions.is_valid((5, 0)) == False, "Failed: (5, 0) should be invalid"
    assert actions.is_valid((0, 5)) == False, "Failed: (0, 5) should be invalid"

    assert actions.is_valid((2, 2)) == False, "Failed: obstacle position should be invalid"

    print("test_valid_position passed!")


def test_moves():
    game = make_game()
    actions = GameActions(game)
    moves = actions.get_moves((0, 0))

    assert (1, 0) in moves, "Failed: down should be valid"
    assert (0, 1) in moves, "Failed: right should be valid"
    assert (-1, 0) not in moves, "Failed: up should be invalid"
    assert (0, -1) not in moves, "Failed: left should be invalid"

    print("test_moves passed!")


def test_pet_move():
    game = make_game("pet")
    actions = GameActions(game)
    result = actions.move_player("right")

    assert result == "moved", "Failed: pet should move"
    assert game.pet_position == (0, 1), "Failed: pet should move to (0, 1)"
    assert game.owner_position == (4, 4), "Failed: owner should not move"

    print("test_pet_move passed!")


def test_owner_move():
    game = make_game("owner")
    actions = GameActions(game)
    result = actions.move_player("left")

    assert result == "moved", "Failed: owner should move"
    assert game.owner_position == (4, 3), "Failed: owner should move to (4, 3)"
    assert game.pet_position == (0, 0), "Failed: pet should not move"

    print("test_owner_move passed!")


def test_bad_move():
    game = make_game("pet")
    actions = GameActions(game)
    result = actions.move_player("up")

    assert result == "invalid", "Failed: moving up should be invalid"
    assert game.pet_position == (0, 0), "Failed: pet should stay in the same position"

    print("test_bad_move passed!")


def test_no_stay():
    game = make_game("pet")
    actions = GameActions(game)
    result = actions.move_player("stay")

    assert result == "invalid", "Failed: stay should not be allowed"
    assert game.pet_position == (0, 0), "Failed: pet should not move"

    print("test_no_stay passed!")


def test_repeat_move():
    game = make_game("pet")
    actions = GameActions(game)
    game.player_moves = ["left", "right"]
    result = actions.move_player("left")

    assert result == "lose", "Failed: left -> right -> left should lose"

    print("test_repeat_move passed!")


def test_caught():
    game = make_game()
    actions = GameActions(game)

    assert actions.is_caught() == False, "Failed: pet and owner are not in the same position"

    game.owner_position = game.pet_position
    assert actions.is_caught() == True, "Failed: pet and owner are in the same position"

    print("test_caught passed!")


def test_path():
    game = make_game()
    game.pet_position = (0, 0)
    game.owner_position = (0, 2)
    game.obstacles = [(1, 1)]

    assert game.has_path() == True, "Failed: there should be a path"

    print("test_path passed!")


def test_path_length():
    game = make_game()
    game.pet_position = (0, 0)
    game.owner_position = (0, 2)
    game.obstacles = []

    assert game.path_length() == 2, "Failed: shortest path should be 2"

    print("test_path_length passed!")


def test_obstacle_path():
    game = make_game()
    actions = GameActions(game)
    game.obstacles = [(0, 1)]
    distance = actions.path_distance((0, 0), (0, 2))

    assert distance == 4, "Failed: obstacle should make the path longer"

    print("test_obstacle_path passed!")


def test_computer_move():
    game = make_game("pet")
    actions = GameActions(game)
    old_pet_position = game.pet_position
    actions.move_random()

    assert game.pet_position == old_pet_position, "Failed: player pet should not move"
    assert actions.is_valid(game.owner_position) == True, "Failed: computer owner should move to a valid position"

    print("test_computer_move passed!")


def test_save_result():
    with tempfile.TemporaryDirectory() as temp_dir:
        filename = os.path.join(temp_dir, "game_results.txt")
        save_result("pet", "2", "Win", filename)
        with open(filename, "r") as file:
            content = file.read()

    assert "| No | Player Name" in content, "Failed: table header should be saved"
    assert "| 1  | Player" in content, "Failed: player name should be saved"
    assert "| Pet" in content, "Failed: role should be saved"
    assert "| Medium" in content, "Failed: difficulty should be saved"
    assert "| Win" in content, "Failed: result should be saved"

    print("test_save_result passed!")

def test_score_calculation():
    score = calculate_score("pet", "2", "Win", 10, 10, 5)

    assert score == 195, "Failed: score should include win, difficulty, rounds, and map size"

    print("test_score_calculation passed!")

def test_scoreboard():
    with tempfile.TemporaryDirectory() as temp_dir:
        filename = os.path.join(temp_dir, "game_results.txt")
        save_result("pet", "1", "Win", filename, 10, 10, 5, "Alice", 120)
        save_result("owner", "3", "Win", filename, 4, 10, 5, "Bob", 300)
        save_result("pet", "2", "Lose", filename, 8, 10, 5, "Cathy", 200)
        scores = read_scores(filename)

    assert scores[0] == ("Bob", 300), "Failed: highest score should be first"
    assert scores[1] == ("Cathy", 200), "Failed: second highest score should be second"
    assert scores[2] == ("Alice", 120), "Failed: third highest score should be third"

    print("test_scoreboard_order passed!")


# run the tests when this file is executed directly
if __name__ == "__main__":
    test_difficulty()
    test_round()
    test_demo()
    test_create_map()
    test_distance()
    test_valid_position()
    test_moves()
    test_pet_move()
    test_owner_move()
    test_bad_move()
    test_no_stay()
    test_repeat_move()
    test_caught()
    test_path()
    test_path_length()
    test_obstacle_path()
    test_computer_move()
    test_save_result()
    test_score_calculation()
    test_scoreboard()

    print()
    print("All tests passed!")
