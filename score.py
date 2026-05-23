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


def get_header():
    header = "+----+---------------+-------+-------+------------+--------+---------+----------+\n"
    header += "| No | Player Name   | Score | Role  | Difficulty | Result | Rounds  | Map Size |\n"
    header += "+----+---------------+-------+-------+------------+--------+---------+----------+\n"
    return header


def make_record(player_role, difficulty, result, current_round, total_rounds, map_size, player_name, score):
    difficulty_name = difficulty_type.get(difficulty, "Easy")
    role_name = role_type.get(player_role, "Pet")

    if player_name is None or player_name.strip() == "":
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

    return {
        "player_name": player_name,
        "score": str(score),
        "role": role_name,
        "difficulty": difficulty_name,
        "result": result,
        "rounds": rounds,
        "map_size": map_text
    }


def read_records(filename="game_results.txt"):
    records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if not line.startswith("|"):
                    continue
                if "Player Name" in line or " No " in line:
                    continue

                parts = line.split("|")

                if len(parts) >= 9:
                    record = {
                        "player_name": parts[2].strip(),
                        "score": parts[3].strip(),
                        "role": parts[4].strip(),
                        "difficulty": parts[5].strip(),
                        "result": parts[6].strip(),
                        "rounds": parts[7].strip(),
                        "map_size": parts[8].strip()
                    }
                    records.append(record)
    except FileNotFoundError:
        pass

    return records


def write_records(records, filename="game_results.txt"):
    with open(filename, "w") as file:
        file.write(get_header())

        for index, record in enumerate(records, start=1):
            row = f"| {index:<2} | {record['player_name']:<13} | {record['score']:<5} | {record['role']:<5} | {record['difficulty']:<10} | {record['result']:<6} | {record['rounds']:<7} | {record['map_size']:<8} |\n"
            file.write(row)


def get_record_score(record):
    try:
        return int(record["score"])
    except ValueError:
        return 0


def save_result(player_role, difficulty, result, filename="game_results.txt", current_round=None, total_rounds=None, map_size=None, player_name=None, score=None, replace_same_player=False):
    new_record = make_record(player_role, difficulty, result, current_round, total_rounds, map_size, player_name, score)
    records = read_records(filename)

    same_name_records = []
    other_records = []

    for record in records:
        if record["player_name"].lower() == new_record["player_name"].lower():
            same_name_records.append(record)
        else:
            other_records.append(record)

    best_old_record = None
    for record in same_name_records:
        if best_old_record is None:
            best_old_record = record
        elif get_record_score(record) > get_record_score(best_old_record):
            best_old_record = record

    if best_old_record is None:
        other_records.append(new_record)
    elif int(new_record["score"]) > get_record_score(best_old_record):
        other_records.append(new_record)
    else:
        other_records.append(best_old_record)

    write_records(other_records, filename)


def read_scores(filename="game_results.txt"):
    scores = []
    records = read_records(filename)

    for record in records:
        try:
            score = int(record["score"])
            scores.append((record["player_name"], score))
        except ValueError:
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
