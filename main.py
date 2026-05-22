from game import Game
from actions import GameActions
from score import calculate_score, save_result, show_top_scores, difficulty_type, role_type


def get_player_name():
    player_name = input("Enter player name: ").strip()
    if player_name == "":
        player_name = "Player"
    return player_name

def get_player_role():
    print("Choose your role:")
    print("1. Pet")
    print("2. Owner")

    choice = input("Enter your choice(1 or 2): ")
    if choice == "1":
        return "pet"
    elif choice == "2":
        return "owner"
    else:
        print("Invalid choice. Pet selected by default.")
        return "pet"

def get_difficulty():
    print("Choose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Enter difficulty(1, 2, or 3): ")
    if difficulty in difficulty_type:
        return difficulty
    else:
        print("Invalid difficulty. Easy selected by default.")
        return "1"

def get_map_size():
    while True:
        try:
            size = int(input("Enter map size n: "))
            if size < 4:
                print("Map size too small. Size changed to 4.")
                size = 4
            return size
        except ValueError:
            print("Please enter a valid number.")

def print_rules():
    print()
    print("Game rules:")
    print("1. The player cannot move left -> right -> left or right -> left -> right in three continuous rounds.")
    print("2. The player cannot move up -> down -> up or down -> up -> down in three continuous rounds.")
    print("3. If the player moves back and forth for three continuous rounds, the player loses immediately.")
    print()

def print_tips(game):
    print("Game tips:")
    if game.player_role == "pet":
        print("Your goal: escape from the owner until the final round.")
    else:
        print("Your goal: catch the pet before the final round.")
    print("The computer is not fully random. It uses the path length to decide a better move.")
    print(f"Map size: {game.n} x {game.n}")
    print()

def main():
    print("Welcome to Pet Escape Game!")
    print()

    player_name = get_player_name()
    size = get_map_size()
    difficulty = get_difficulty()
    player_role = get_player_role()
    game = Game(size, difficulty, player_role)
    actions = GameActions(game)

    print_rules()
    print(f"You are playing as: {role_type.get(game.player_role, 'Pet')}")
    print(f"Difficulty: {difficulty_type.get(game.difficulty, 'Easy')}")
    print_tips(game)

    final_result = ""

    while game.current_round <= game.total_rounds:
        game.display_map()
        direction = input("Enter move: up / down / left / right: ")
        result = actions.move_player(direction)

        if result == "lose":
            game.display_map()
            print("You lose!")
            final_result = "Lose"
            break
        if actions.is_caught():
            game.display_map()
            print("The owner caught the pet!")
            if game.player_role == "owner":
                print("You win!")
                final_result = "Win"
            else:
                print("You lose!")
                final_result = "Lose"
            break

        actions.move_random()

        if actions.is_caught():
            game.display_map()
            print("The owner caught the pet!")
            if game.player_role == "owner":
                print("You win!")
                final_result = "Win"
            else:
                print("You lose!")
                final_result = "Lose"
            break
        if game.current_round == game.total_rounds:
            game.display_map()
            print("The pet escaped!")
            if game.player_role == "pet":
                print("You win!")
                final_result = "Win"
            else:
                print("You lose!")
                final_result = "Lose"
            break
        game.current_round += 1

    if final_result != "":
        score = calculate_score(game.player_role, game.difficulty, final_result, game.current_round, game.total_rounds, game.n)
        save_result(game.player_role, game.difficulty, final_result, current_round=game.current_round, total_rounds=game.total_rounds, map_size=game.n, player_name=player_name, score=score)
        print("Game result saved to game_results.txt")
        print(f"Your score: {score}")
        show_top_scores()


if __name__ == "__main__":
    main()
