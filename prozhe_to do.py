# IMPORT HA======================================================
import sqlite3
import tkinter as tk
from tkinter import messagebox
# DEF HA=========================================================
def ijade_db():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
# ====================================================================================
def afzudane_task():
    task = entry.get()
    if task.strip() == "":
        messagebox.showwarning("Khata!!!","Lotafan Yek Task Entekhan Konid")
    else:
        conn = sqlite3.connect("todo.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
        conn.commit()
        conn.close()
        entry.delete(0, tk.END)
        bargozary_task()
# ====================================================================================
def bargozary_task():
    listbox.delete(0, tk.END)
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, task FROM tasks")
    for row in cursor.fetchall():
        listbox.insert(tk.END, f"{row[0]} - {row[1]}")
    conn.close()
# ====================================================================================
def hazfe_task():
    try:
        selected_item = listbox.get(listbox.curselection())
        task_id = selected_item.split(" - ")[0] 
        conn = sqlite3.connect("todo.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
        bargozary_task()
    except:
        messagebox.showwarning("Khata!!!","Lotafan Yek Task Entekhan Konid")

# PANJERE====================================================================
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x400")

frame = tk.Frame(root)
frame.pack(pady=10)

entry = tk.Entry(frame, width=25, font=("Arial", 14))
entry.grid(row=0, column=0, padx=5)

add_button = tk.Button(frame, text="Afzudan" ,command=afzudane_task)
add_button.grid(row=0, column=1)

listbox = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
listbox.pack(pady=10)

delete_button = tk.Button(root, text="Hazf", command=hazfe_task)
delete_button.pack()

# EJRA======================================================================    
ijade_db()
bargozary_task()
root.mainloop()
