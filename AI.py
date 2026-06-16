import random
import Logika_Game as gl

SIZE = gl.SIZE

# Память сложного ИИ
hunt_targets = []
last_hit = None  # Запоминаем первое попадание в корабль
hit_direction = None  # Направление добивания


def reset_ai_memory():
    global hunt_targets, last_hit, hit_direction
    hunt_targets = []
    last_hit = None
    hit_direction = None


# ==========================
# ЛЁГКИЙ ИИ
# ==========================
def easy_ai(shot_board):
    available = []
    for y in range(SIZE):
        for x in range(SIZE):
            if shot_board[y][x] == 0:
                available.append((x, y))
    return random.choice(available)


# ==========================
# СРЕДНИЙ ИИ
# ==========================
def medium_ai(shot_board):
    for y in range(SIZE):
        for x in range(SIZE):
            if shot_board[y][x] == 2:
                neighbors = []
                directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < SIZE and 0 <= ny < SIZE and shot_board[ny][nx] == 0):
                        neighbors.append((nx, ny))
                if neighbors:
                    return random.choice(neighbors)
    return easy_ai(shot_board)


# ==========================
# СЛОЖНЫЙ ИИ
# ==========================
def hard_ai(shot_board):
    global hunt_targets, last_hit, hit_direction

    # 1. Сначала проверяем список целей (добивание)
    while hunt_targets:
        x, y = hunt_targets.pop(0)
        if (0 <= x < SIZE and 0 <= y < SIZE and shot_board[y][x] == 0):
            return (x, y)

    # 2. Ищем попадания для добивания
    for y in range(SIZE):
        for x in range(SIZE):
            if shot_board[y][x] == 2:
                # Если это первое попадание в корабле
                if last_hit is None:
                    last_hit = (x, y)
                    # Добавляем все 4 направления
                    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < SIZE and 0 <= ny < SIZE and shot_board[ny][nx] == 0):
                            hunt_targets.append((nx, ny))
                    if hunt_targets:
                        return hunt_targets.pop(0)

                # Если уже есть направление — продолжаем в нём
                elif hit_direction:
                    nx, ny = x + hit_direction[0], y + hit_direction[1]
                    if (0 <= nx < SIZE and 0 <= ny < SIZE and shot_board[ny][nx] == 0):
                        return (nx, ny)
                    # Если в этом направлении нельзя — очищаем
                    hit_direction = None
                    last_hit = None
                    hunt_targets.clear()

                # Если направления нет — ищем соседей
                else:
                    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                    random.shuffle(directions)
                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < SIZE and 0 <= ny < SIZE and shot_board[ny][nx] == 0):
                            # Проверяем, есть ли второе попадание в этом направлении
                            nx2, ny2 = x + dx * 2, y + dy * 2
                            if (0 <= nx2 < SIZE and 0 <= ny2 < SIZE and shot_board[ny2][nx2] == 2):
                                hit_direction = (dx, dy)  # Нашли направление!
                            return (nx, ny)

    # 3. Шахматная стратегия
    checker = []
    for y in range(SIZE):
        for x in range(SIZE):
            if shot_board[y][x] == 0:
                if (x + y) % 2 == 0:
                    checker.append((x, y))

    if checker:
        return random.choice(checker)

    # 4. Если всё остальное не сработало
    return easy_ai(shot_board)


# ==========================
# ОБЩИЙ ВЫЗОВ
# ==========================
def ai_move(shot_board, level="hard"):
    if level == "easy":
        return easy_ai(shot_board)
    if level == "medium":
        return medium_ai(shot_board)
    return hard_ai(shot_board)