import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------- Database ----------
conn = sqlite3.connect("fitness.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS fitness(
id INTEGER PRIMARY KEY AUTOINCREMENT,
exercise TEXT,
steps INTEGER,
duration INTEGER,
calories INTEGER,
date TEXT
)
""")

conn.commit()

# ---------- Main Window ----------
root = tk.Tk()
root.title("Fitness Tracker App")
root.geometry("950x650")
root.configure(bg="#EAF6FF")

title = tk.Label(
    root,
    text="🏃 Fitness Tracker App",
    font=("Arial",22,"bold"),
    bg="#EAF6FF",
    fg="#0B5394"
)
title.pack(pady=10)

# ---------- Input Frame ----------
frame = tk.Frame(root,bg="#EAF6FF")
frame.pack(pady=10)

tk.Label(frame,text="Exercise",
font=("Arial",11,"bold"),
bg="#EAF6FF").grid(row=0,column=0,padx=5,pady=5)

exercise_entry = tk.Entry(frame,width=25)
exercise_entry.grid(row=0,column=1,padx=5)

tk.Label(frame,text="Steps",
font=("Arial",11,"bold"),
bg="#EAF6FF").grid(row=0,column=2,padx=5)

steps_entry = tk.Entry(frame,width=15)
steps_entry.grid(row=0,column=3,padx=5)

tk.Label(frame,text="Duration",
font=("Arial",11,"bold"),
bg="#EAF6FF").grid(row=1,column=0,padx=5,pady=5)

duration_entry = tk.Entry(frame,width=25)
duration_entry.grid(row=1,column=1,padx=5)

tk.Label(frame,text="Calories",
font=("Arial",11,"bold"),
bg="#EAF6FF").grid(row=1,column=2,padx=5)

calories_entry = tk.Entry(frame,width=15)
calories_entry.grid(row=1,column=3,padx=5)

tk.Label(frame,text="Date",
font=("Arial",11,"bold"),
bg="#EAF6FF").grid(row=2,column=0,padx=5,pady=5)

date_entry = tk.Entry(frame,width=25)
date_entry.grid(row=2,column=1,padx=5)

# ---------- Buttons Frame ----------
button_frame = tk.Frame(root,bg="#EAF6FF")
button_frame.pack(pady=10)

# ---------- Table ----------
columns=("ID","Exercise","Steps","Duration","Calories","Date")

tree = ttk.Treeview(
root,
columns=columns,
show="headings",
height=12
)

for col in columns:
    tree.heading(col,text=col)
    tree.column(col,width=130)

tree.pack(pady=10)

# ---------- Dashboard ----------
summary = tk.Frame(root,bg="#EAF6FF")
summary.pack(pady=10)

workout_label = tk.Label(
summary,
text="Total Workouts : 0",
font=("Arial",11,"bold"),
bg="#EAF6FF"
)
workout_label.grid(row=0,column=0,padx=15)

steps_label = tk.Label(
summary,
text="Total Steps : 0",
font=("Arial",11,"bold"),
bg="#EAF6FF"
)
steps_label.grid(row=0,column=1,padx=15)

duration_label = tk.Label(
summary,
text="Total Duration : 0",
font=("Arial",11,"bold"),
bg="#EAF6FF"
)
duration_label.grid(row=0,column=2,padx=15)

calories_label = tk.Label(
summary,
text="Total Calories : 0",
font=("Arial",11,"bold"),
bg="#EAF6FF"
)
calories_label.grid(row=0,column=3,padx=15)# ---------- Functions ----------

def clear_fields():
    exercise_entry.delete(0, tk.END)
    steps_entry.delete(0, tk.END)
    duration_entry.delete(0, tk.END)
    calories_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)


def update_summary():
    cursor.execute("SELECT COUNT(*), IFNULL(SUM(steps),0), IFNULL(SUM(duration),0), IFNULL(SUM(calories),0) FROM fitness")
    data = cursor.fetchone()

    workout_label.config(text=f"Total Workouts : {data[0]}")
    steps_label.config(text=f"Total Steps : {data[1]}")
    duration_label.config(text=f"Total Duration : {data[2]}")
    calories_label.config(text=f"Total Calories : {data[3]}")


def view_records():
    tree.delete(*tree.get_children())

    cursor.execute("SELECT * FROM fitness")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)

    update_summary()


def add_record():
    exercise = exercise_entry.get()
    steps = steps_entry.get()
    duration = duration_entry.get()
    calories = calories_entry.get()
    date = date_entry.get()

    if exercise == "" or steps == "" or duration == "" or calories == "" or date == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    cursor.execute(
        "INSERT INTO fitness(exercise,steps,duration,calories,date) VALUES(?,?,?,?,?)",
        (exercise, steps, duration, calories, date)
    )

    conn.commit()

    clear_fields()
    view_records()

    messagebox.showinfo("Success", "Record Added Successfully")


def delete_record():
    selected = tree.focus()

    if selected == "":
        messagebox.showwarning("Warning", "Select a record")
        return

    values = tree.item(selected)["values"]

    cursor.execute("DELETE FROM fitness WHERE id=?", (values[0],))
    conn.commit()

    view_records()

    messagebox.showinfo("Deleted", "Record Deleted Successfully")


# ---------- Buttons ----------

tk.Button(
    button_frame,
    text="➕ Add Record",
    bg="#4CAF50",
    fg="white",
    width=15,
    command=add_record
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="📋 View Records",
    bg="#2196F3",
    fg="white",
    width=15,
    command=view_records
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="🗑 Delete",
    bg="#F44336",
    fg="white",
    width=15,
    command=delete_record
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="🧹 Clear",
    bg="#FF9800",
    fg="white",
    width=15,
    command=clear_fields
).grid(row=0, column=3, padx=5)

tk.Button(
    button_frame,
    text="❌ Exit",
    bg="black",
    fg="white",
    width=15,
    command=root.destroy
).grid(row=0, column=4, padx=5)

view_records()

root.mainloop()

conn.close()