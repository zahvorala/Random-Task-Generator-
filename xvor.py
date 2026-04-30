import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
import random
from datetime import datetime

class RandomTaskGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("700x500")

        self.predefined_tasks = [
            {"task": "Прочитать статью", "category": "Учёба"},
            {"task": "Сделать зарядку", "category": "Спорт"},
            {"task": "Написать отчёт", "category": "Работа"},
            {"task": "Изучить новую тему", "category": "Учёба"},
            {"task": "Пробежать 3 км", "category": "Спорт"},
            {"task": "Проверить почту", "category": "Работа"}
        ]

        self.history = []
        self.load_history()
        self.setup_ui()

    def setup_ui(self):
        control_frame = ttk.Frame(self.root)
        control_frame.pack(pady=10)

        ttk.Button(control_frame, text="Сгенерировать задачу",
                   command=self.generate_random_task).pack(side="left", padx=5)
        ttk.Button(control_frame, text="Добавить задачу",
                   command=self.add_new_task).pack(side="left", padx=5)

        self.current_task_label = ttk.Label(
            self.root, text="Нажмите «Сгенерировать задачу»",
            font=("Arial", 12), wraplength=600, justify="center"
        )
        self.current_task_label.pack(pady=20)

        filter_frame = ttk.Frame(self.root)
        filter_frame.pack(pady=10)

        ttk.Label(filter_frame, text="Фильтр по типу:").grid(row=0, column=0, padx=5)
        self.filter_category = ttk.Combobox(
            filter_frame, values=["Все", "Учёба", "Спорт", "Работа"], width=15
        )
        self.filter_category.set("Все")
        self.filter_category.grid(row=0, column=1, padx=5)

        ttk.Button(filter_frame, text="Применить фильтр",
                   command=self.apply_filter).grid(row=0, column=2, padx=5)
        ttk.Button(filter_frame, text="Сбросить фильтр",
                   command=self.clear_filter).grid(row=0, column=3, padx=5)

        columns = ("ID", "Задача", "Категория", "Дата и время")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=12)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=300 if col == "Задача" else 100 if col == "Категория" else 80)

        self.tree.pack(padx=10, pady=10, fill="both", expand=True)
        self.refresh_table()

    def validate_task(self, task_text):
        if not task_text.strip():
            messagebox.showerror("Ошибка", "Задача не может быть пустой")
            return False
        return True

    def add_new_task(self):
        task_text = simpledialog.askstring("Новая задача", "Введите текст задачи:")
        if task_text is None or not self.validate_task(task_text):
            return

        category = simpledialog.askstring(
            "Категория задачи", "Выберите категорию (Учёба/Спорт/Работа):",
            initialvalue="Учёба"
        )
        if category is None or category not in ["Учёба", "Спорт", "Работа"]:
            messagebox.showerror("Ошибка", "Категория должна быть: Учёба, Спорт или Работа")
            return

        self.predefined_tasks.append({"task": task_text, "category": category})
        messagebox.showinfo("Успех", "Задача добавлена в список предопределённых")

    def generate_random_task(self):
        if not self.predefined_tasks:
            messagebox.showwarning("Предупреждение", "Список задач пуст. Добавьте задачи сначала.")
            return

        selected_task = random.choice(self.predefined_tasks)

        record = {
            "id": len(self.history) + 1,
            "task": selected_task["task"],
            "category": selected_task["category"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.history.append(record)
        self.save_history()
        self.refresh_table()

        self.current_task_label.config(
            text=f"Текущая задача: {selected_task['task']} ({selected_task['category']})"
        )

    def refresh_table(self, data=None):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in (data if data is not None else self.history):
            self.tree.insert("", "end", values=(record["id"], record["task"], record["category"], record["timestamp"]))

    def apply_filter(self):
        category_filter = self.filter_category.get()
        filtered = self.history if category_filter == "Все" else \
                   [r for r in self.history if r["category"] == category_filter]
        self.refresh_table(filtered)

    def clear_filter(self):
        self.filter_category.set("Все")
        self.refresh_table()

    def save_history(self):
         try:
             with open("task_history.json", "w", encoding="utf-8") as f:
                 json.dump(self.history, f, ensure_ascii=False, indent=4)
         except Exception as e:
             messagebox.showerror("Ошибка", f"Ошибка сохранения истории: {e}")

    def load_history(self):
         if os.path.exists("task_history.json"):
             try:
                 with open("task_history.json", "r", encoding="utf-8") as f:
                     self.history = json.load(f)
             except Exception as e:
                 messagebox.showerror("Ошибка", f"Ошибка загрузки истории: {e}")
                 self.history = []
         else:
             self.history = []

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskGenerator(root)
    root.mainloop()