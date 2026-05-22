import random


class GameActions:
    def __init__(self, game):
        self.game = game

    def is_valid(self, pos):
        row = pos[0]
        col = pos[1]

        if row < 0 or row >= self.game.n:
            return False
        if col < 0 or col >= self.game.n:
            return False
        if pos in self.game.obstacles:
            return False
        return True

    def distance(self, pos1, pos2):
        row1 = pos1[0]
        col1 = pos1[1]

        row2 = pos2[0]
        col2 = pos2[1]

        return abs(row1 - row2) + abs(col1 - col2)

    def path_distance(self, start, end):
        queue = []
        visited = []

        queue.append((start, 0))
        while len(queue) > 0:
            data = queue.pop(0)
            pos = data[0]
            dis = data[1]

            if pos == end:
                return dis
            if pos in visited:
                continue
            visited.append(pos)

            row = pos[0]
            col = pos[1]
            next_pos = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]

            for new_pos in next_pos:
                if self.is_valid(new_pos):
                    if new_pos not in visited:
                        queue.append((new_pos, dis + 1))
        return 9999

    def get_moves(self, pos):
        moves = []
        row = pos[0]
        col = pos[1]
        up = (row - 1, col)
        down = (row + 1, col)
        left = (row, col - 1)
        right = (row, col + 1)

        if self.is_valid(up):
            moves.append(up)
        if self.is_valid(down):
            moves.append(down)
        if self.is_valid(left):
            moves.append(left)
        if self.is_valid(right):
            moves.append(right)
        if len(moves) == 0:
            moves.append(pos)
        return moves

    def is_repeating_move(self, direction):
        if len(self.game.player_moves) < 2:
            return False

        first = self.game.player_moves[-2]
        second = self.game.player_moves[-1]

        if first == "left" and second == "right" and direction == "left":
            return True
        if first == "right" and second == "left" and direction == "right":
            return True
        if first == "up" and second == "down" and direction == "up":
            return True
        if first == "down" and second == "up" and direction == "down":
            return True
        return False

    def move_player(self, direction):
        direction = direction.lower()

        if self.game.player_role == "pet":
            pos = self.game.pet_position
            name = "Pet"
        else:
            pos = self.game.owner_position
            name = "Owner"
        if direction == "stay":
            print("You cannot stay in the same position.")
            return "invalid"
        if direction not in ["up", "down", "left", "right"]:
            print("Invalid direction.")
            return "invalid"
        if self.is_repeating_move(direction):
            print("You moved back and forth for three rounds. You lose!")
            return "lose"

        row = pos[0]
        col = pos[1]

        if direction == "up":
            new_pos = (row - 1, col)
        elif direction == "down":
            new_pos = (row + 1, col)
        elif direction == "left":
            new_pos = (row, col - 1)
        else:
            new_pos = (row, col + 1)

        if self.is_valid(new_pos):
            if self.game.player_role == "pet":
                self.game.pet_position = new_pos
            else:
                self.game.owner_position = new_pos
            self.game.player_moves.append(direction)

            print(f"{name} moves {direction}.")
            return "moved"
        else:
            print(f"Invalid move. {name} stays in the same position.")
            return "invalid"

    def move_random(self):
        chance = random.randint(1, 100)

        if self.game.difficulty == "1":
            smart_chance = 70
        elif self.game.difficulty == "2":
            smart_chance = 80
        elif self.game.difficulty == "3":
            smart_chance = 95
        else:
            smart_chance = 60

        # player is pet, computer is owner
        if self.game.player_role == "pet":
            current = self.game.owner_position
            target = self.game.pet_position
            moves = self.get_moves(current)

            # owner tries to get closer
            if chance <= smart_chance:
                best_dis = 9999
                best_moves = []

                for move in moves:
                    new_dis = self.path_distance(move, target)
                    if new_dis < best_dis:
                        best_dis = new_dis
                        best_moves = [move]
                    elif new_dis == best_dis:
                        best_moves.append(move)
                self.game.owner_position = random.choice(best_moves)
            else:
                self.game.owner_position = random.choice(moves)

        # player is owner, computer is pet
        else:
            current = self.game.pet_position
            target = self.game.owner_position
            moves = self.get_moves(current)

            # pet tries to run away
            if chance <= smart_chance:
                best_dis = -1
                best_moves = []
                for move in moves:
                    new_dis = self.path_distance(move, target)
                    if new_dis > best_dis:
                        best_dis = new_dis
                        best_moves = [move]
                    elif new_dis == best_dis:
                        best_moves.append(move)
                self.game.pet_position = random.choice(best_moves)
            else:
                self.game.pet_position = random.choice(moves)

    def is_caught(self):
        if self.game.pet_position == self.game.owner_position:
            return True
        else:
            return False