from tkinter import *
def show_frame(frame):
    frame.tkraise()

# Создаём основное окно
top = Tk()
top.geometry("700x700")

# Создаём контейнер для страниц
container = Frame(top)
container.pack(fill="both", expand=True)

# Определяем страницы (фреймы)
frame1 = Frame(container)
frame2 = Frame(container)

# Располагаем все страницы в одном месте друг на друга
for frame in (frame1, frame2):
    frame.grid(row=0, column=0, sticky='nsew')

# Добавляем элементы на первую страницу
label1 = Label(frame1, text="Моё игоровое поле")
label1.pack(pady=10)
button1 = Button(frame1, text="Игровое поле противника", command=lambda: show_frame(frame2))
button1.pack()

# Добавляем элементы на вторую страницу
label2 = Label(frame2, text="Моё игоровое поле")
label2.pack(pady=10)
button2 = Button(frame2, text="Игровое поле противника", command=lambda: show_frame(frame1))
button2.pack()

# Показываем первую страницу
show_frame(frame1)

top.mainloop()