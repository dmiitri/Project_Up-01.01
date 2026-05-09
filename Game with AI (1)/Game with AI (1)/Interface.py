from tkinter import *
import random
from AI import *
#ЦВЕТА
BG_COLOR = "#0B1F3A"
GRID_COLOR = "#1E90FF"
TEXT_COLOR = "#E6F0FF"
SHIP_COLOR = "#4CAF50"
HIT_COLOR = "#FF4C4C"
MISS_COLOR = "#CCCCCC"
PANEL_COLOR = "#142A4A"
BUTTON_COLOR = "#1E90FF"
BUTTON_ACTIVE = "#63B8FF"

#НАСТРОЙКИ
size_canvas_x = 800
size_canvas_y = 800
s_x = s_y = 10
step_x = size_canvas_x // s_x
step_y = size_canvas_y // s_y
menu_x = 250

enemy_ships = [[0 for _ in range(s_x)] for _ in range(s_y)]
user_nickname = ""

shots = [[0 for _ in range(s_x)] for _ in range(s_y)]
hits = 0
total_ship_cells = 0
game_over = False

#ОКНО
root = Tk()
root.title("Морской Бой")
root.resizable(0, 0)

canvas = Canvas(root,
                width=size_canvas_x + menu_x,
                height=size_canvas_y,
                bg=BG_COLOR,
                highlightthickness=0)
canvas.pack()


#ОКНО ВВОДА
def show_nickname_dialog():
    global user_nickname

    dialog = Toplevel(root)
    dialog.overrideredirect(True)
    dialog.configure(bg=BG_COLOR)
    dialog.lift()
    dialog.attributes("-topmost", True)
    dialog.grab_set()

    width, height = 400, 220
    x = (dialog.winfo_screenwidth() - width) // 2
    y = (dialog.winfo_screenheight() - height) // 2
    dialog.geometry(f"{width}x{height}+{x}+{y}")

    frame = Frame(dialog, bg=PANEL_COLOR)
    frame.place(relwidth=1, relheight=1)

    Label(frame, text="⚓ МОРСКОЙ БОЙ",
          font=("Segoe UI", 16, "bold"),
          fg=TEXT_COLOR, bg=PANEL_COLOR).pack(pady=10)

    entry_frame = Frame(frame, bg=BUTTON_COLOR, padx=2, pady=2)
    entry_frame.pack(pady=10)

    entry = Entry(entry_frame,
                  font=("Segoe UI", 12),
                  bd=0,
                  justify="center",
                  bg=BG_COLOR,
                  fg="white",
                  insertbackground="white")
    entry.pack()
    entry.focus_set()

    def submit():
        global user_nickname
        name = entry.get().strip()
        if name:
            user_nickname = name
            dialog.destroy()
            start_game()
        else:
            entry_frame.config(bg="red")

    btn = Button(frame,
                 text="НАЧАТЬ",
                 command=submit,
                 bg=BUTTON_COLOR,
                 fg="white",
                 relief="flat")
    btn.pack(pady=10)

    dialog.bind("<Return>", lambda e: submit())


#ИГРА
def start_game():
    global shots, hits, game_over

    canvas.delete("all")

    # фон
    canvas.create_rectangle(0, 0, size_canvas_x, size_canvas_y, fill=BG_COLOR, outline="")
    canvas.create_rectangle(size_canvas_x, 0, size_canvas_x + menu_x, size_canvas_y, fill=PANEL_COLOR, outline="")

    shots = [[0 for _ in range(s_x)] for _ in range(s_y)]
    hits = 0
    game_over = False

    root.title(f"Морской Бой — {user_nickname}")

    draw_table()
    generate_enemy_ships()
    setup_buttons()

    canvas.create_text(size_canvas_x//2, 20,
                       text="МОРСКОЙ БОЙ",
                       font=("Segoe UI", 22, "bold"),
                       fill=TEXT_COLOR)

def draw_table():
    for i in range(s_x + 1):
        canvas.create_line(step_x * i, 0, step_x * i, size_canvas_y, fill=GRID_COLOR)

    for i in range(s_y + 1):
        canvas.create_line(0, step_y * i, size_canvas_x, step_y * i, fill=GRID_COLOR)

def styled_button(text, command, y):
    btn = Button(root,
                 text=text,
                 command=command,
                 bg=BUTTON_COLOR,
                 fg="white",
                 activebackground=BUTTON_ACTIVE,
                 font=("Segoe UI", 10, "bold"),
                 relief="flat",
                 cursor="hand2",
                 width=20)
    btn.place(x=size_canvas_x + 20, y=y)

def setup_buttons():
    styled_button("Показать корабли", button_show_enemy, 40)
    styled_button("Новая игра", button_begin_again, 90)

    canvas.create_text(size_canvas_x + menu_x // 2, 160,
                       text=f"Игрок:\n{user_nickname}",
                       font=("Segoe UI", 14, "bold"),
                       fill=TEXT_COLOR)

def button_show_enemy():
    for i in range(s_x):
        for j in range(s_y):
            if enemy_ships[j][i] > 0:
                canvas.create_rectangle(i*step_x+2, j*step_y+2,
                                        i*step_x+step_x-2, j*step_y+step_y-2,
                                        fill=SHIP_COLOR, outline="")

def button_begin_again():
    start_game()

def add_to_all(event):
    global hits, game_over

    if game_over:
        return

    x = event.x // step_x
    y = event.y // step_y

    if not (0 <= x < s_x and 0 <= y < s_y):
        return

    if shots[y][x]:
        return

    shots[y][x] = 1

    if enemy_ships[y][x]:
        hits += 1
        color = HIT_COLOR
    else:
        color = MISS_COLOR

    canvas.create_oval(x*step_x+10, y*step_y+10,
                       x*step_x+step_x-10, y*step_y+step_y-10,
                       fill=color, outline="")

    # счёт
    canvas.delete("score")
    canvas.create_text(size_canvas_x + menu_x // 2, 250,
                       text=f"Попадания: {hits}",
                       fill=TEXT_COLOR,
                       font=("Segoe UI", 12),
                       tag="score")

    if hits == total_ship_cells:
        game_over = True
        canvas.create_text(size_canvas_x//2, size_canvas_y//2,
                           text="ПОБЕДА!",
                           font=("Segoe UI", 40, "bold"),
                           fill="#FFD700")

def generate_enemy_ships():
    global enemy_ships, total_ship_cells
    enemy_ships = [[random.choice([0,0,0,1]) for _ in range(s_x)] for _ in range(s_y)]
    total_ship_cells = sum(enemy_ships[i][j] for i in range(s_y) for j in range(s_x))

#обработчик клика
canvas.bind("<Button-1>", add_to_all)

#ЗАПУСК
root.after(100, show_nickname_dialog)
root.mainloop()