difficulty_type = {
    "1": "Easy",
    "2": "Medium",
    "3": "Hard"
}

role_type = {
    "pet": "Pet",
    "owner": "Owner"
}


def calculate_score(player_role, difficulty, result, current_round, total_rounds, map_size):
    base_score = {
        "1": 50,
        "2": 70,
        "3": 100
    }

    base = base_score.get(difficulty, 50)

    if result == "Win":
        if player_role == "owner":
            round_score = (total_rounds - current_round + 1) * 10
        else:
            round_score = current_round * 10
        score = base + round_score + map_size * 5
    else:
        score = current_round * 5 + map_size

    return score


def save_result(player_role, difficulty, result, filename="game_results.txt", current_round=None, total_rounds=None, map_size=None, player_name=None, score=None):
    difficulty_name = difficulty_type.get(difficulty, "Easy")
    role_name = role_type.get(player_role, "Pet")

    if player_name is None:
        player_name = "Player"
    if score is None:
        score = 0
    if current_round is None or total_rounds is None:
        rounds = "-"
    else:
        rounds = f"{current_round}/{total_rounds}"
    if map_size is None:
        map_text = "-"
    else:
        map_text = f"{map_size}x{map_size}"

    header = "+----+---------------+-------+-------+------------+--------+---------+----------+\n"
    header += "| No | Player Name   | Score | Role  | Difficulty | Result | Rounds  | Map Size |\n"
    header += "+----+---------------+-------+-------+------------+--------+---------+----------+\n"

    try:
        with open(filename, "r") as file:
            old_content = file.read()
    except FileNotFoundError:
        old_content = ""

    record_number = 1
    for line in old_content.splitlines():
        if line.startswith("|") and "Player Name" not in line and " No " not in line:
            record_number += 1

    row = f"| {record_number:<2} | {player_name:<13} | {score:<5} | {role_name:<5} | {difficulty_name:<10} | {result:<6} | {rounds:<7} | {map_text:<8} |\n"

    with open(filename, "a") as file:
        if old_content.strip() == "":
            file.write(header)
        file.write(row)


def read_scores(filename="game_results.txt"):
    scores = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line.startswith("|") and "Player Name" not in line and " No " not in line:
                    parts = line.split("|")
                    if len(parts) >= 4:
                        name = parts[2].strip()
                        score_text = parts[3].strip()
                        try:
                            score = int(score_text)
                            scores.append((name, score))
                        except ValueError:
                            pass
    except FileNotFoundError:
        pass

    scores.sort(key=lambda item: item[1], reverse=True)
    return scores


def show_top_scores(filename="game_results.txt"):
    scores = read_scores(filename)

    print()
    print("Top 3 Scores:")

    if len(scores) == 0:
        print("No scores yet.")
        return

    top_scores = scores[:3]
    for index, data in enumerate(top_scores, start=1):
        name = data[0]
        score = data[1]
        print(f"{index}. {name}: {score} points")
