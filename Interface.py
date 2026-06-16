from tkinter import *
from tkinter import messagebox
import Logika_Game as gl
import AI as ai
CELL = 40
SIZE = 10
FIELD_WIDTH = CELL * SIZE
OFFSET = FIELD_WIDTH + 80

BG = "#101820"
TEXT = "white"

root = None
canvas = None

game_state = {
    "mode": "ai",
    "ai_level": "hard",
    "current_player": 1,
    "game_over": False,
    "nick1": "Игрок 1",
    "nick2": "Игрок 2",
    "switch_pending": False
}


def launch():
    global root
    root = Tk()
    root.withdraw()  # Скрываем главное окно
    show_start()
    root.mainloop()


def show_start():
    # Создаём окно меню как главное
    menu_window = Toplevel(root)
    menu_window.title("Морской бой - Меню")
    menu_window.geometry("400x550")
    menu_window.configure(bg=BG)
    menu_window.resizable(False, False)

    # При закрытии окна меню - выходим из игры
    menu_window.protocol("WM_DELETE_WINDOW", root.quit)

    # Заголовок
    Label(menu_window, text="МОРСКОЙ БОЙ",
          font=("Arial", 20, "bold"),
          fg=TEXT, bg=BG).pack(pady=20)

    # Имя игрока 1
    Label(menu_window, text="Имя Игрока 1:", fg=TEXT, bg=BG, font=("Arial", 12)).pack()
    e1 = Entry(menu_window, font=("Arial", 12), justify=CENTER)
    e1.insert(0, "Игрок 1")
    e1.pack(pady=5)

    # Имя игрока 2 (пока скрыто)
    name2_frame = Frame(menu_window, bg=BG)

    Label(name2_frame, text="Имя Игрока 2:", fg=TEXT, bg=BG, font=("Arial", 12)).pack()
    e2 = Entry(name2_frame, font=("Arial", 12), justify=CENTER)
    e2.insert(0, "Игрок 2")
    e2.pack()

    # Выбор режима
    mode = StringVar(value="ai")

    mode_frame = Frame(menu_window, bg=BG)
    mode_frame.pack(pady=15)

    Label(mode_frame, text="Режим игры:", fg=TEXT, bg=BG, font=("Arial", 14, "bold")).pack()

    Radiobutton(mode_frame, text="🤖 Против ИИ", variable=mode,
                value="ai", fg=TEXT, bg=BG, font=("Arial", 12),
                selectcolor=BG, activebackground=BG,
                command=lambda: toggle_mode()).pack(anchor='w')

    Radiobutton(mode_frame, text="👥 Игрок против Игрока", variable=mode,
                value="pvp", fg=TEXT, bg=BG, font=("Arial", 12),
                selectcolor=BG, activebackground=BG,
                command=lambda: toggle_mode()).pack(anchor='w')

    # Выбор сложности (только для ИИ)
    level_frame = Frame(menu_window, bg=BG)

    Label(level_frame, text="Сложность ИИ:", fg=TEXT, bg=BG, font=("Arial", 14, "bold")).pack()
    level = StringVar(value="hard")

    Radiobutton(level_frame, text="😊 Лёгкий", variable=level,
                value="easy", fg=TEXT, bg=BG, font=("Arial", 12),
                selectcolor=BG, activebackground=BG).pack(anchor='w')
    Radiobutton(level_frame, text="🤔 Средний", variable=level,
                value="medium", fg=TEXT, bg=BG, font=("Arial", 12),
                selectcolor=BG, activebackground=BG).pack(anchor='w')
    Radiobutton(level_frame, text="😈 Сложный", variable=level,
                value="hard", fg=TEXT, bg=BG, font=("Arial", 12),
                selectcolor=BG, activebackground=BG).pack(anchor='w')

    level_frame.pack(pady=10)

    # Кто ходит первым (только для PvP)
    first_player_frame = Frame(menu_window, bg=BG)
    first_player = StringVar(value="1")

    Label(first_player_frame, text="Кто ходит первым:", fg=TEXT, bg=BG, font=("Arial", 12, "bold")).pack()

    Radiobutton(first_player_frame, text="Игрок 1", variable=first_player,
                value="1", fg=TEXT, bg=BG, font=("Arial", 11),
                selectcolor=BG, activebackground=BG).pack(anchor='w')
    Radiobutton(first_player_frame, text="Игрок 2", variable=first_player,
                value="2", fg=TEXT, bg=BG, font=("Arial", 11),
                selectcolor=BG, activebackground=BG).pack(anchor='w')

    def toggle_mode():
        if mode.get() == "ai":
            level_frame.pack(pady=10)
            name2_frame.pack_forget()
            first_player_frame.pack_forget()
        else:
            level_frame.pack_forget()
            name2_frame.pack(pady=5)
            first_player_frame.pack(pady=10)

    toggle_mode()  # Начальное состояние

    def start():
        game_state["nick1"] = e1.get() or "Игрок 1"
        game_state["mode"] = mode.get()
        game_state["ai_level"] = level.get()
        game_state["current_player"] = 1
        game_state["switch_pending"] = False

        if mode.get() == "ai":
            game_state["nick2"] = "Компьютер"
        else:
            game_state["nick2"] = e2.get() or "Игрок 2"
            game_state["current_player"] = int(first_player.get())

        # Закрываем меню и создаём игровое окно
        menu_window.destroy()
        create_game_window()

    Button(menu_window, text="🚀 НАЧАТЬ ИГРУ", command=start,
           font=("Arial", 14, "bold"), bg="#4CAF50", fg="white",
           padx=30, pady=10, cursor="hand2").pack(pady=20)

    # Центрирование окна меню
    menu_window.update_idletasks()
    w = menu_window.winfo_width()
    h = menu_window.winfo_height()
    x = (menu_window.winfo_screenwidth() // 2) - (w // 2)
    y = (menu_window.winfo_screenheight() // 2) - (h // 2)
    menu_window.geometry(f"+{x}+{y}")


def create_game_window():
    """Создаёт игровое окно после закрытия меню"""
    global canvas, root
    if canvas:
        canvas.destroy()
    # Настраиваем главное окно
    root.deiconify()  # Показываем главное окно
    root.title("Морской бой")
    root.geometry(f"{FIELD_WIDTH * 2 + 200}x{FIELD_WIDTH + 120}")
    root.configure(bg=BG)

    canvas = Canvas(root, width=FIELD_WIDTH * 2 + 200, height=FIELD_WIDTH + 120,
                    bg=BG, highlightthickness=0)
    canvas.pack()

    # Центрируем окно
    root.update_idletasks()
    w = root.winfo_width()
    h = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (w // 2)
    y = (root.winfo_screenheight() // 2) - (h // 2)
    root.geometry(f"+{x}+{y}")
    start_game()


def start_game():
    canvas.delete("all")
    for widget in root.winfo_children():
        if isinstance(widget, Frame) and widget != canvas:
            widget.destroy()
    gl.reset_game()
    gl.place_random(gl.p1,1)
    gl.place_random(gl.p2,1)
    canvas.unbind("<Button-1>")
    draw()
    if game_state["mode"] == "pvp":
        show_curtain()
    else:
        if game_state["current_player"] == 1:
            canvas.bind("<Button-1>",click)
        else:
            root.after(500,ai_turn)

def draw():
    canvas.delete("all")

    # Заголовок с информацией о ходе
    current_nick = game_state[f"nick{game_state['current_player']}"]
    mode_text = "🤖 ИИ" if game_state["mode"] == "ai" else "👥 PvP"

    canvas.create_text(FIELD_WIDTH + 80, 25,
                       text=f"🎯 Ход: {current_nick} | {mode_text}",
                       fill="white",
                       font=("Arial", 14, "bold"))

    if game_state["mode"] == "pvp":
        if game_state["current_player"] == 1:
            # Ходит Игрок 1
            canvas.create_text(FIELD_WIDTH // 2, 45,
                               text=f"Поле {game_state['nick1']} (Вы)",
                               fill="white", font=("Arial", 12))
            canvas.create_text(OFFSET + FIELD_WIDTH // 2, 45,
                               text=f"Поле {game_state['nick2']} (Противник)",
                               fill="white", font=("Arial", 12))

            # СЛЕВА: поле игрока 1 - его корабли И результаты выстрелов игрока 2 по нему
            draw_board(0, 60, gl.p1, gl.s2, True)
            # СПРАВА: поле игрока 2 - скрытые корабли И СВОИ выстрелы по врагу
            draw_board(OFFSET, 60, gl.p2, gl.s1, False)
        else:
            # Ходит Игрок 2
            canvas.create_text(FIELD_WIDTH // 2, 45,
                               text=f"Поле {game_state['nick2']} (Вы)",
                               fill="white", font=("Arial", 12))
            canvas.create_text(OFFSET + FIELD_WIDTH // 2, 45,
                               text=f"Поле {game_state['nick1']} (Противник)",
                               fill="white", font=("Arial", 12))

            # СЛЕВА: поле игрока 2 - его корабли И результаты выстрелов игрока 1 по нему
            draw_board(0, 60, gl.p2, gl.s1, True)
            # СПРАВА: поле игрока 1 - скрытые корабли И СВОИ выстрелы по врагу
            draw_board(OFFSET, 60, gl.p1, gl.s2, False)
    else:
        # В ИИ режиме
        canvas.create_text(FIELD_WIDTH // 2, 45, text="Ваше поле", fill="white", font=("Arial", 12))
        canvas.create_text(OFFSET + FIELD_WIDTH // 2, 45, text="Поле противника", fill="white", font=("Arial", 12))

        # Игрок 1 видит своё поле с выстрелами ИИ по нему
        draw_board(0, 60, gl.p1, gl.s2, True)
        # И поле врага со своими выстрелами
        draw_board(OFFSET, 60, gl.p2, gl.s1, False)


def draw_board(xo, yo, board, shots, show_ships):
    canvas.create_rectangle(xo, yo, xo + FIELD_WIDTH, yo + FIELD_WIDTH,
                            outline="white", width=2)

    for i in range(SIZE + 1):
        canvas.create_line(xo + i * CELL, yo,
                           xo + i * CELL, yo + FIELD_WIDTH,
                           fill="gray", width=1)
        canvas.create_line(xo, yo + i * CELL,
                           xo + FIELD_WIDTH, yo + i * CELL,
                           fill="gray", width=1)

    for y in range(SIZE):
        for x in range(SIZE):
            cx = xo + x * CELL + CELL // 2
            cy = yo + y * CELL + CELL // 2

            if show_ships and board[y][x] == 1:
                canvas.create_rectangle(
                    cx - 15, cy - 15,
                    cx + 15, cy + 15,
                    fill="#4CAF50",
                    outline="#2E7D32"
                )

            if shots[y][x] == 1:
                canvas.create_oval(cx - 5, cy - 5, cx + 5, cy + 5,
                                   fill="#90CAF9", outline="")
            elif shots[y][x] == 2:
                canvas.create_line(cx - 12, cy - 12, cx + 12, cy + 12,
                                   fill="red", width=3)
                canvas.create_line(cx + 12, cy - 12, cx - 12, cy + 12,
                                   fill="red", width=3)


def click(event):
    if game_state["game_over"]:
        return

    # Проверяем клик по правому полю (поле противника)
    if not (OFFSET <= event.x < OFFSET + FIELD_WIDTH and 60 <= event.y < 60 + FIELD_WIDTH):
        return

    x = (event.x - OFFSET) // CELL
    y = (event.y - 60) // CELL

    current = game_state["current_player"]

    if game_state["mode"] == "ai":
        if current != 1:
            return

        result = gl.shoot(1, x, y)
        if result == "repeat":
            return

        draw()

        winner = gl.check_winner()
        if winner:
            finish(winner)
            return

        if result == "miss":
            game_state["current_player"] = 2
            draw()
            root.after(500, ai_turn)

    else:  # PvP режим
        result = gl.shoot(current, x, y)
        if result == "repeat":
            return

        draw()

        winner = gl.check_winner()
        if winner:
            finish(winner)
            return

        if result == "miss":
            # Меняем игрока
            game_state["current_player"] = 3 - current  # 1->2, 2->1
            draw()
            # Показываем шторку
            show_curtain()


def show_curtain():
    """Показывает шторку при передаче хода"""
    canvas.unbind("<Button-1>")
    # Создаём шторку на весь экран
    curtain = Frame(root, bg=BG)
    curtain.place(x=0, y=0, width=FIELD_WIDTH * 2 + 200, height=FIELD_WIDTH + 120)

    # Заголовок
    Label(curtain, text="ПЕРЕДАЧА ХОДА",
          font=("Arial", 28, "bold"),
          fg="#FFD700", bg=BG).pack(pady=30)

    # Имя текущего игрока
    current_player = game_state['current_player']
    key = f'nick{current_player}'
    player_nick = game_state[key]

    Label(curtain,
          text=f"Сейчас ходит:\n{player_nick}",
          font=("Arial", 20),
          fg="white", bg=BG).pack(pady=20)

    # Инструкция
    Label(curtain,
          text="Передайте управление этому игроку\nи нажмите кнопку ГОТОВ",
          font=("Arial", 12),
          fg="gray", bg=BG).pack(pady=10)

    def ready():
        """Убираем шторку и продолжаем игру"""
        curtain.destroy()
        draw()
        canvas.bind("<Button-1>", click)

    # Кнопка готовности (становится активной через 2 секунды)
    btn = Button(curtain, text="🎯 ГОТОВ!",
                 command=ready,
                 font=("Arial", 16, "bold"),
                 bg="#4CAF50", fg="white",
                 padx=30, pady=10,
                 cursor="hand2")
    btn.pack(pady=20)

    # Задержка 2 секунды перед активацией кнопки (чтобы случайно не нажали)
    btn.config(state="disabled")
    root.after(2000, lambda: btn.config(state="normal"))


def ai_turn():
    x, y = ai.ai_move(gl.s2, game_state["ai_level"])
    result = gl.shoot(2, x, y)

    print(f"ИИ стреляет в ({x},{y}): {result}")
    print(f"p2_hits={gl.p2_hits}, p1_ship_cells={gl.p1_ship_cells}")

    draw()

    winner = gl.check_winner()
    print(f"Проверка победителя: {winner}")

    if winner:
        finish(winner)
        return

    if result == "miss":
        game_state["current_player"] = 1
        draw()
    else:
        root.after(500, ai_turn)


def finish(winner):
    game_state["game_over"] = True
    canvas.unbind("<Button-1>")

    winner_nick = game_state[f"nick{winner}"]

    # Создаём красивое окно победы
    win = Toplevel(root)
    win.title("Игра окончена!")
    win.geometry("400x250")
    win.configure(bg=BG)

    win.update_idletasks()
    w = win.winfo_width()
    h = win.winfo_height()
    x = (win.winfo_screenwidth() // 2) - (w // 2)
    y = (win.winfo_screenheight() // 2) - (h // 2)
    win.geometry(f"+{x}+{y}")

    Label(win, text="🎉 ПОБЕДА! 🎉",
          font=("Arial", 24, "bold"),
          fg="#FFD700", bg=BG).pack(pady=20)

    Label(win, text=f"Победитель: {winner_nick}",
          font=("Arial", 16),
          fg=TEXT, bg=BG).pack(pady=10)
    def new_game():
        win.destroy()
        game_state["game_over"] = False
        game_state["current_player"] = 1
        game_state["switch_pending"] = False
        canvas.delete("all")
        root.withdraw()
        show_start()
    Button(win, text="🔄 Новая игра", command=new_game,font=("Arial", 14),bg="#4CAF50", fg="white",padx=20, pady=10).pack(pady=20)