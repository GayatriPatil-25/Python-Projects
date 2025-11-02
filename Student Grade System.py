import tkinter as tk
from tkinter import ttk, messagebox

students = []  # In-memory student list

# Calculate Grade
def calculate_grade(marks):
    marks = int(marks)
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"

# Add student
def add_student():
    name = name_var.get()
    roll = roll_var.get()
    marks = marks_var.get()

    if name == "" or roll == "" or marks == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    if not marks.isdigit():
        messagebox.showerror("Error", "Marks must be numeric!")
        return

    grade = calculate_grade(marks)
    students.append([name, roll, marks, grade])
    
    messagebox.showinfo("Success", "Student Added Successfully!")
    clear_fields()
    show_students()

# Show student in table
def show_students():
    table.delete(*table.get_children())
    for i, student in enumerate(students):
        table.insert("", "end", values=[i+1] + student)

def clear_fields():
    name_var.set("")
    roll_var.set("")
    marks_var.set("")

# Get selected row
def get_data(event):
    selected = table.focus()
    data = table.item(selected)
    global index
    row = data["values"]

    if row:
        index = row[0] - 1
        name_var.set(row[1])
        roll_var.set(row[2])
        marks_var.set(row[3])

# Update
def update_student():
    marks = marks_var.get()
    if not marks.isdigit():
        messagebox.showerror("Error", "Marks must be numeric!")
        return
    
    grade = calculate_grade(marks)
    students[index] = [name_var.get(), roll_var.get(), marks_var.get(), grade]

    messagebox.showinfo("Updated", "Student Updated Successfully!")
    clear_fields()
    show_students()

# Delete
def delete_student():
    students.pop(index)
    messagebox.showinfo("Deleted", "Student Deleted Successfully!")
    clear_fields()
    show_students()

# GUI Setup
root = tk.Tk()
root.title("Student Grade System")
root.geometry("750x450")
root.config(bg="#e8f4ff")

tk.Label(root, text="Student Grade System", font=("Arial", 20, "bold"), bg="#e8f4ff").pack(pady=10)

form_frame = tk.Frame(root, bg="#e8f4ff")
form_frame.pack()

name_var = tk.StringVar()
roll_var = tk.StringVar()
marks_var = tk.StringVar()

# Input UI
tk.Label(form_frame, text="Name:", bg="#e8f4ff", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10, pady=5)
tk.Entry(form_frame, textvariable=name_var, width=30).grid(row=0, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Roll No:", bg="#e8f4ff", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=10, pady=5)
tk.Entry(form_frame, textvariable=roll_var, width=30).grid(row=1, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Marks:", bg="#e8f4ff", font=("Arial", 10, "bold")).grid(row=2, column=0, padx=10, pady=5)
tk.Entry(form_frame, textvariable=marks_var, width=30).grid(row=2, column=1, padx=10, pady=5)

# Buttons
tk.Button(form_frame, text="Add", command=add_student, bg="#4caf50", fg="white", width=12).grid(row=0, column=2, padx=10)
tk.Button(form_frame, text="Update", command=update_student, bg="#2196f3", fg="white", width=12).grid(row=1, column=2, padx=10)
tk.Button(form_frame, text="Delete", command=delete_student, bg="#f44336", fg="white", width=12).grid(row=2, column=2, padx=10)
tk.Button(form_frame, text="Clear", command=clear_fields, bg="#9e9e9e", fg="white", width=12).grid(row=3, column=2, padx=10)

# Table
columns = ("No", "Name", "Roll No", "Marks", "Grade")
table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=130)

table.pack(fill=tk.BOTH, expand=True, pady=20)
table.bind("<ButtonRelease-1>", get_data)

root.mainloop()
