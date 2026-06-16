import random

SIZE = 10
SHIP_SIZES = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]

p1 = []
p2 = []

s1 = []
s2 = []

p1_hits = 0
p2_hits = 0

p1_ship_cells = 0
p2_ship_cells = 0


def create_empty_board():
    return [[0 for _ in range(SIZE)] for _ in range(SIZE)]


def reset_game():
    global p1, p2, s1, s2
    global p1_hits, p2_hits
    global p1_ship_cells, p2_ship_cells

    p1 = create_empty_board()
    p2 = create_empty_board()

    s1 = create_empty_board()
    s2 = create_empty_board()

    p1_hits = 0
    p2_hits = 0

    p1_ship_cells = 0
    p2_ship_cells = 0

    # Сбрасываем память ИИ
    import AI as ai
    ai.reset_ai_memory()


def can_place(board, x, y, size, horizontal):
    if horizontal:
        if x + size > SIZE:
            return False
    else:
        if y + size > SIZE:
            return False

    for i in range(size):
        cx = x + i if horizontal else x
        cy = y if horizontal else y + i

        for dy in range(-1, 2):
            for dx in range(-1, 2):
                nx = cx + dx
                ny = cy + dy

                if 0 <= nx < SIZE and 0 <= ny < SIZE:
                    if board[ny][nx] == 1:
                        return False

    return True


def place_random(board, player_num):
    global p1_ship_cells, p2_ship_cells

    cells_count = 0

    for ship_size in SHIP_SIZES:
        placed = False
        attempts = 0

        while not placed and attempts < 1000:
            x = random.randint(0, SIZE - 1)
            y = random.randint(0, SIZE - 1)
            horizontal = random.choice([True, False])

            if can_place(board, x, y, ship_size, horizontal):
                for i in range(ship_size):
                    cx = x + i if horizontal else x
                    cy = y + i if not horizontal else y
                    board[cy][cx] = 1
                    cells_count += 1
                placed = True

            attempts += 1

        if not placed:
            print(f"ОШИБКА: не удалось разместить корабль размером {ship_size} после {attempts} попыток")

    if player_num == 1:
        p1_ship_cells = cells_count
        print(f"Игрок 1: размещено {p1_ship_cells} клеток кораблей")
    else:
        p2_ship_cells = cells_count
        print(f"Игрок 2: размещено {p2_ship_cells} клеток кораблей")


def shoot(attacker, x, y):
    global p1_hits, p2_hits

    if attacker == 1:
        if s1[y][x] != 0:
            return "repeat"

        if p2[y][x] == 1:
            s1[y][x] = 2
            p1_hits += 1
            return "hit"

        s1[y][x] = 1
        return "miss"

    else:
        if s2[y][x] != 0:
            return "repeat"

        if p1[y][x] == 1:
            s2[y][x] = 2
            p2_hits += 1
            return "hit"

        s2[y][x] = 1
        return "miss"


def check_winner():
# Используем прямой подсчёт оставшихся клеток
    p2_remaining = get_remaining_cells(p2, s1)  # Сколько осталось у ИИ
    p1_remaining = get_remaining_cells(p1, s2)  # Сколько осталось у игрока

    print(f"Осталось кораблей у ИИ: {p2_remaining}")
    print(f"Осталось кораблей у игрока: {p1_remaining}")

    if p2_remaining == 0:
        print("ПОБЕДИЛ ИГРОК 1!")
        return 1
    if p1_remaining == 0:
        print("ПОБЕДИЛ ИГРОК 2!")
        return 2

    return None


def get_remaining_cells(board, shots):
    count = 0
    for y in range(SIZE):
        for x in range(SIZE):
            if board[y][x] == 1 and shots[y][x] != 2:
                count += 1
    return count
