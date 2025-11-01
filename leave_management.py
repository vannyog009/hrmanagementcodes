import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import get_db_connection

def apply_leave(emp_id):
    def submit_leave():
        start_date = entry_start_date.get()
        end_date = entry_end_date.get()
        reason = entry_reason.get()
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("INSERT INTO leaves (emp_id, start_date, end_date, reason, status) VALUES (%s, %s, %s, %s, 'Pending')", (emp_id, start_date, end_date, reason))
        db.commit()
        messagebox.showinfo("Success", "Leave applied successfully!")
        db.close()
        leave_window.destroy()

    leave_window = tk.Toplevel()
    leave_window.title("Apply Leave")
    leave_window.geometry("400x300")

    tk.Label(leave_window, text="Start Date (YYYY-MM-DD):").pack(pady=5)
    entry_start_date = ttk.Entry(leave_window)
    entry_start_date.pack(pady=5)

    tk.Label(leave_window, text="End Date (YYYY-MM-DD):").pack(pady=5)
    entry_end_date = ttk.Entry(leave_window)
    entry_end_date.pack(pady=5)

    tk.Label(leave_window, text="Reason:").pack(pady=5)
    entry_reason = ttk.Entry(leave_window)
    entry_reason.pack(pady=5)

    submit_button = tk.Button(leave_window, text="Submit", command=submit_leave, bg="#3498db", fg="white")
    submit_button.pack(pady=10)
