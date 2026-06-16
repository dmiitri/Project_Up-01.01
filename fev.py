import tkinter as tk

root = tk.Tk()
root.title("Структурированное приложение")

# Верхняя панель с информацией
top_frame = tk.Frame(root, bg="lightblue", height=50)
top_frame.pack(fill="x")
tk.Label(top_frame, text="Добро пожаловать!", bg="lightblue").pack(pady=10)

# Основная область ввода
input_frame = tk.Frame(root, padx=20, pady=20)
input_frame.pack()
tk.Label(input_frame, text="Данные:").grid(row=0, column=0)
entry = tk.Entry(input_frame)
entry.grid(row=0, column=1)

# Панель кнопок
button_frame = tk.Frame(root)
button_frame.pack(pady=10)
tk.Button(button_frame, text="Сохранить").pack(side="left", padx=5)
tk.Button(button_frame, text="Очистить").pack(side="left", padx=5)

root.mainloop()
