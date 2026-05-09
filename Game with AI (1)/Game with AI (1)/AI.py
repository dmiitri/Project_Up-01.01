import tkinter as tk
from tkinter import messagebox


def submit_nickname():
    # Получаем текст из поля и убираем лишние пробелы по краям
    nickname = entry.get().strip()

    if nickname:
        messagebox.showinfo("Успех", f"Ваш никнейм: {nickname}")
        # Здесь можно сохранить nickname в переменную, файл или БД
    else:
        messagebox.showwarning("Ошибка", "Пожалуйста, введите никнейм!")


# 1. Создаём главное окно
root = tk.Tk()
root.title("Ввод никнейма")
root.geometry("320x180")
root.resizable(False, False)  # Запрещаем менять размер

# 2. Элементы интерфейса
label = tk.Label(root, text="Введите ваш никнейм:", font=("Segoe UI", 12))
label.pack(pady=(20, 5))

entry = tk.Entry(root, font=("Segoe UI", 12), justify="center")
entry.pack(pady=5)
entry.focus_set()  # Сразу ставим курсор в поле ввода

button = tk.Button(
    root,
    text="Продолжить",
    font=("Segoe UI", 11),
    command=submit_nickname
)
button.pack(pady=15)

# Привязываем клавишу Enter для удобства
root.bind("<Return>", lambda event: submit_nickname())

# 3. Запускаем главный цикл
root.mainloop