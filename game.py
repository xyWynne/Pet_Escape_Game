import random


class Game:
    def __init__(self, n: int, difficulty: str, player_role: str, test_mode=False):
        self.n = n
        self.difficulty = difficulty
        self.player_role = player_role.lower()

        self.empty = "⬜"
        self.pet = "🐱"
        self.owner = "🧑"
        self.obstacle = "🪨 "

        self.current_round = 1
        self.player_moves = []
        self.pet_position = (0, 0)
        self.owner_position = (self.n - 1, self.n - 1)

        self.obstacles = []
        self.obstacle_num = 0
        self.smart_chance = 70
        self.total_rounds = 0
        self.set_difficulty_settings()

        if not test_mode:
            # Randomly set pet and owner positions
            self.start_positions()

            # Generate obstacles
            self.make_obstacles()

        # Obtain the real path length and update the round limit.
        path = self.path_length()
        self.set_total_rounds(path)

    def set_difficulty_settings(self):
        if self.difficulty == "1":
            self.obstacle_num = self.n
            self.smart_chance = 70
        elif self.difficulty == "2":
            self.obstacle_num = self.n + 2
            self.smart_chance = 85
        elif self.difficulty == "3":
            self.obstacle_num = self.n * 2
            self.smart_chance = 100
        else:
            print("Invalid difficulty. Easy mode selected.")
            self.difficulty = "1"
            self.obstacle_num = self.n
            self.smart_chance = 70

    def set_total_rounds(self, path):
        # If player is pet, more rounds means harder because the pet must survive longer.
        if self.player_role == "pet":
            if self.difficulty == "1":
                self.total_rounds = path + 3
            elif self.difficulty == "2":
                self.total_rounds = path + 5
            elif self.difficulty == "3":
                self.total_rounds = path + 7
            else:
                self.total_rounds = path + 3

        # If player is owner, fewer rounds means harder because the owner has less time to catch the pet.
        else:
            if self.difficulty == "1":
                self.total_rounds = path + 7
            elif self.difficulty == "2":
                self.total_rounds = path + 5
            elif self.difficulty == "3":
                self.total_rounds = path + 3
            else:
                self.total_rounds = path + 7

    def distance(self, pos1, pos2):
        row1 = pos1[0]
        col1 = pos1[1]
        row2 = pos2[0]
        col2 = pos2[1]

        return abs(row1 - row2) + abs(col1 - col2)

    def start_positions(self):
        min_distance = self.n - 1

        while True:
            pet_row = random.randint(0, self.n - 1)
            pet_col = random.randint(0, self.n - 1)
            owner_row = random.randint(0, self.n - 1)
            owner_col = random.randint(0, self.n - 1)

            pet_pos = (pet_row, pet_col)
            owner_pos = (owner_row, owner_col)

            if pet_pos == owner_pos:
                continue
            if self.distance(pet_pos, owner_pos) < min_distance:
                continue

            self.pet_position = pet_pos
            self.owner_position = owner_pos
            break

    def make_obstacles(self):
        # These positions cannot have obstacles
        no_obstacles = []
        no_obstacles.append(self.pet_position)
        no_obstacles.append(self.owner_position)

        # No obstacles around pet
        pet_row = self.pet_position[0]
        pet_col = self.pet_position[1]
        no_obstacles.append((pet_row - 1, pet_col))
        no_obstacles.append((pet_row + 1, pet_col))
        no_obstacles.append((pet_row, pet_col - 1))
        no_obstacles.append((pet_row, pet_col + 1))

        # No obstacles around owner
        owner_row = self.owner_position[0]
        owner_col = self.owner_position[1]
        no_obstacles.append((owner_row - 1, owner_col))
        no_obstacles.append((owner_row + 1, owner_col))
        no_obstacles.append((owner_row, owner_col - 1))
        no_obstacles.append((owner_row, owner_col + 1))

        # Remove positions outside the map
        valid_positions = []
        for pos in no_obstacles:
            row = pos[0]
            col = pos[1]
            if row >= 0 and row < self.n and col >= 0 and col < self.n:
                if pos not in valid_positions:
                    valid_positions.append(pos)

        max_obstacles = self.n * self.n - len(valid_positions)

        if self.obstacle_num > max_obstacles:
            self.obstacle_num = max_obstacles

        attempts = 0
        max_attempts = 100

        while True:
            attempts += 1
            self.obstacles = []
            while len(self.obstacles) < self.obstacle_num:
                row = random.randint(0, self.n - 1)
                col = random.randint(0, self.n - 1)
                pos = (row, col)

                if pos in valid_positions:
                    continue
                if pos in self.obstacles:
                    continue
                self.obstacles.append(pos)
            if self.has_path():
                break

            # If the program tries too many random maps, reduce obstacles.
            # This avoids getting stuck forever when the map is too blocked.
            if attempts >= max_attempts:
                attempts = 0
                if self.obstacle_num > 0:
                    self.obstacle_num -= 1
                else:
                    break

    def has_path(self):
        if self.path_length() == self.n * self.n:
            return False
        else:
            return True

    def path_length(self, start=None, end=None):
        if start is None:
            start = self.pet_position
        if end is None:
            end = self.owner_position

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
                new_row = new_pos[0]
                new_col = new_pos[1]

                if new_row < 0 or new_row >= self.n:
                    continue
                if new_col < 0 or new_col >= self.n:
                    continue
                if new_pos in self.obstacles:
                    continue
                if new_pos in visited:
                    continue
                queue.append((new_pos, dis + 1))

        return self.n * self.n

    def create_map(self):
        grid = []

        for row in range(self.n):
            line = []
            for col in range(self.n):
                line.append(self.empty)
            grid.append(line)

        for pos in self.obstacles:
            row = pos[0]
            col = pos[1]
            grid[row][col] = self.obstacle

        pet_row = self.pet_position[0]
        pet_col = self.pet_position[1]
        owner_row = self.owner_position[0]
        owner_col = self.owner_position[1]
        grid[pet_row][pet_col] = self.pet
        grid[owner_row][owner_col] = self.owner

        return grid

    def display_map(self, final=False):
        grid = self.create_map()
        print()
        if final:
            print("Final Map")
        else:
            print(f"Round: {self.current_round} / {self.total_rounds}")
        print()

        for row in range(self.n):
            line = ""
            for col in range(self.n):
                line += grid[row][col] + " "
            print(line)
        print()
