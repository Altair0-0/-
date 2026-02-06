import tkinter as tk
from tkinter import ttk
import sqlite3

class ToyFactoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Фабрика игрушек")

        # Подключение к базе данных
        self.conn = sqlite3.connect('toy_factory.db')
        self.cursor = self.conn.cursor()

        # Создание таблицы (если её не существует)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS toys (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type TEXT,
                material TEXT,
                price REAL
            )
        ''')
        self.conn.commit()

        # UI elements
        self.name_label = ttk.Label(root, text="Название:")
        self.name_entry = ttk.Entry(root)

        self.type_label = ttk.Label(root, text="Тип:")
        self.type_entry = ttk.Entry(root)

        self.material_label = ttk.Label(root, text="Материал:")
        self.material_entry = ttk.Entry(root)

        self.price_label = ttk.Label(root, text="Цена:")
        self.price_entry = ttk.Entry(root)

        self.add_button = ttk.Button(root, text="Добавить игрушку", command=self.add_toy)
        self.view_button = ttk.Button(root, text="Просмотреть все игрушки", command=self.view_toys)
        self.search_button = ttk.Button(root, text="Поиск игрушки по названию", command=self.search_toy)

        # Treeview для отображения данных
        self.tree = ttk.Treeview(root, columns=('ID', 'Название', 'Тип', 'Материал', 'Цена'), show='headings')
        self.tree.heading('ID', text='ID')
        self.tree.heading('Название', text='Название')
        self.tree.heading('Тип', text='Тип')
        self.tree.heading('Материал', text='Материал')
        self.tree.heading('Цена', text='Цена')

        # Layout
        self.name_label.grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        self.type_label.grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.type_entry.grid(row=1, column=1, padx=5, pady=5)

        self.material_label.grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.material_entry.grid(row=2, column=1, padx=5, pady=5)

        self.price_label.grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.price_entry.grid(row=3, column=1, padx=5, pady=5)

        self.add_button.grid(row=4, column=0, columnspan=2, padx=5, pady=5)
        self.view_button.grid(row=5, column=0, columnspan=2, padx=5, pady=5)
        self.search_button.grid(row=6, column=0, columnspan=2, padx=5, pady=5)
        self.tree.grid(row=7, column=0, columnspan=2, padx=5, pady=5)

    def add_toy(self):
        name = self.name_entry.get()
        type_ = self.type_entry.get()
        material = self.material_entry.get()
        price = self.price_entry.get()

        try:
            price = float(price)
            self.cursor.execute("INSERT INTO toys (name, type, material, price) VALUES (?, ?, ?, ?)", (name, type_, material, price))
            self.conn.commit()
            self.clear_entries()
            self.view_toys()
        except ValueError:
            tk.messagebox.showerror("Ошибка", "Некорректный формат цены.")

    def view_toys(self):
        # Clear existing data in the treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.cursor.execute("SELECT * FROM toys")
        for row in self.cursor.fetchall():
            self.tree.insert("", tk.END, values=row)

    def search_toy(self):
        search_term = self.name_entry.get()
        # Clear existing data in the treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.cursor.execute("SELECT * FROM toys WHERE name LIKE ?", ('%' + search_term + '%',))
        for row in self.cursor.fetchall():
            self.tree.insert("", tk.END, values=row)


    def clear_entries(self):
        self.name_entry.delete(0, tk.END)
        self.type_entry.delete(0, tk.END)
        self.material_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

    def close(self):
        self.conn.close()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ToyFactoryApp(root)
    root.protocol("WM_DELETE_WINDOW", app.close)  # Handle window close event
    root.mainloop()
