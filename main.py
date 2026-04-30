import tkinter as tk
from tkinter import ttk, messagebox
import json
import random

class RandomTaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        
        # Предопределённые задачи с типами
        self.predefined_tasks = [
            {"task": "Прочитать статью", "type": "учёба"},
            {"task": "Сделать зарядку", "type": "спорт"},
            {"task": "Проверить почту", "type": "работа"},
            {"task": "Поупражняться в английском", "type": "учёба"},
            {"task": "Пробежка на 3 км", "type": "спорт"}
        ]
        self.history = []
        self.load_data()
        
        self.create_widgets()

    def create_widgets(self):
        # Поле для добавления новых задач
        tk.Label(self.root, text="Новая задача:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.new_task_entry = tk.Entry(self.root, width=30)
        self.new_task_entry.grid(row=0, column=1, padx=5, pady=5)

        # Выбор типа задачи
        tk.Label(self.root, text="Тип задачи:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.task_type_var = tk.StringVar(value="учёба")
        types = ["учёба", "спорт", "работа"]
        type_combo = ttk.Combobox(self.root, textvariable=self.task_type_var, values=types, state="readonly")
        type_combo.grid(row=1, column=1, padx=5, pady=5)

        # Кнопка добавления новой задачи
        tk.Button(self.root, text="Добавить задачу", command=self.add_task).grid(row=2, column=0, columnspan=2, pady=5)

        # Кнопка генерации случайной задачи
        tk.Button(self.root, text="Сгенерировать задачу", command=self.generate_task, bg="lightgreen").grid(row=3, column=0, columnspan=2, pady=10)

        # Отображение сгенерированной задачи
        tk.Label(self.root, text="Текущая задача:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.current_task_label = tk.Label(self.root, text="Нет задачи", fg="blue", font=("Arial", 10, "bold"))
        self.current_task_label.grid(row=4, column=1, padx=5, pady=5, sticky="w")

        # Фильтр по типу
        tk.Label(self.root, text="Фильтр по типу:").grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.filter_var = tk.StringVar(value="все")
        filter_combo = ttk.Combobox(
            self.root,
            textvariable=self.filter_var,
            values=["все", "учёба", "спорт", "работа"],
            state="readonly"
        )
        filter_combo.grid(row=5, column=1, padx=5, pady=5)
        tk.Button(self.root, text="Применить фильтр", command=self.apply_filter).grid(row=6, column=0, columnspan=2, pady=5)

        # Список истории задач
        tk.Label(self.root, text="История задач:").grid(row=7, column=0, padx=5, pady=5, sticky="w")
        self.history_listbox = tk.Listbox(self.root, height=10, width=40)
        self.history_listbox.grid(row=8, column=0, columnspan=2, padx=5, pady=5, sticky="nsew")

        # Кнопки сохранения и загрузки
        tk.Button(self.root, text="Сохранить историю", command=self.save_data).grid(row=9, column=0, pady=5)
        tk.Button(self.root, text="Загрузить историю", command=self.load_data).grid(row=9, column=1, pady=5)

    def validate_task(self, task):
        if not task.strip():
            messagebox.showerror("Ошибка", "Задача не может быть пустой.")
            return False
        return True

    def add_task(self):
        task = self.new_task_entry.get()
        if self.validate_task(task):
            new_task = {"task": task, "type": self.task_type_var.get()}
            self.predefined_tasks.append(new_task)
            self.new_task_entry.delete(0, tk.END)
            messagebox.showinfo("Успех", "Задача добавлена в список.")

    def generate_task(self):
        if not self.predefined_tasks:
            messagebox.showwarning("Предупреждение", "Нет задач для генерации. Добавьте задачи сначала.")
            return
        selected_task = random.choice(self.predefined_tasks)
        self.current_task_label.config(text=f"{selected_task['task']} ({selected_task['type']})")
        self.history.append(selected_task)
        self.update_history()

    def update_history(self):
        self.history_listbox.delete(0, tk.END)
        filtered_history = self.history
        filter_type = self.filter_var.get()
        if filter_type != "все":
            filtered_history = [task for task in self.history if task["type"] == filter_type]
        for task in filtered_history:
            self.history_listbox.insert(tk.END, f"{task['task']} ({task['type']})")

    def apply_filter(self):
        self.update_history()

    def save_data(self):
        data = {
            "predefined_tasks": self.predefined_tasks,
            "history": self.history
        }
        with open("task_history.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        messagebox.showinfo("Успех", "История сохранена в task_history.json")

    def load_data(self):
        try:
            with open("task_history.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                self.predefined_tasks = data.get("predefined_tasks", self.predefined_tasks)
                self.history = data.get("history", [])
            self.update_history()
            messagebox.showinfo("Успех", "Данные загружены из task_history.json")
        except FileNotFoundError:
            messagebox.showinfo("Информация", "Файл истории не найден. Используется стандартный набор задач.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskGenerator(root)
    root.mainloop()
