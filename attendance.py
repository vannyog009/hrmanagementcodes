import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import get_db_connection

def mark_attendance(emp_id):
    def submit_attendance():
        date = entry_date.get()
        status = var_status.get()
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO attendance (emp_id, date, status) VALUES (%s, %s, %s)", (emp_id, date, status))
        db.commit()
        messagebox.showinfo("Success", "Attendance marked successfully!")
        db.close()
        attendance_window.destroy()

    attendance_window = tk.Toplevel()
    attendance_window.title("Mark Attendance")
    attendance_window.geometry("400x200")

    tk.Label(attendance_window, text="Date (YYYY-MM-DD):").pack(pady=5)
    entry_date = ttk.Entry(attendance_window)
    entry_date.pack(pady=5)

    tk.Label(attendance_window, text="Status:").pack(pady=5)
    var_status = tk.StringVar(value="Present")
    ttk.Radiobutton(attendance_window, text="Present", variable=var_status, value="Present").pack()
    ttk.Radiobutton(attendance_window, text="Absent", variable=var_status, value="Absent").pack()

    submit_button = tk.Button(attendance_window, text="Submit", command=submit_attendance, bg="#3498db", fg="white")
    submit_button.pack(pady=10)
