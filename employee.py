import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import get_db_connection
from leave_management import apply_leave
from attendance import mark_attendance
from reports import generate_salary_slip

def show_employee_dashboard(emp_id):
    def view_profile():
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM employees WHERE emp_id=%s", (emp_id,))
        employee = cursor.fetchone()
        profile_window = tk.Toplevel()
        profile_window.title("Profile")
        profile_window.geometry("400x300")
        tk.Label(profile_window, text=f"Name: {employee[1]}").pack(pady=5)
        tk.Label(profile_window, text=f"Email: {employee[2]}").pack(pady=5)
        tk.Label(profile_window, text=f"Phone: {employee[3]}").pack(pady=5)
        tk.Label(profile_window, text=f"Department: {employee[7]}").pack(pady=5)
        tk.Label(profile_window, text=f"Position: {employee[8]}").pack(pady=5)
        db.close()

    def view_salary_slip():
        month = entry_month.get()
        generate_salary_slip(emp_id, month)
        messagebox.showinfo("Success", f"Salary slip for {month} generated!")

    # Main Employee Dashboard Window
    root = tk.Tk()
    root.title("Employee Dashboard")
    root.geometry("600x400")
    root.configure(bg="#f0f8ff")

    # Title
    tk.Label(root, text="Employee Dashboard", font=("Helvetica", 16, "bold"), bg="#f0f8ff", fg="#2c3e50").pack(pady=10)

    # Buttons Frame
    buttons_frame = tk.Frame(root, bg="#f0f8ff")
    buttons_frame.pack(pady=20)

    # Profile Button
    profile_button = tk.Button(buttons_frame, text="View Profile", command=view_profile, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    profile_button.grid(row=0, column=0, padx=10, pady=10)

    # Apply Leave Button
    leave_button = tk.Button(buttons_frame, text="Apply Leave", command=lambda: apply_leave(emp_id), font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    leave_button.grid(row=0, column=1, padx=10, pady=10)

    # Mark Attendance Button
    attendance_button = tk.Button(buttons_frame, text="Mark Attendance", command=lambda: mark_attendance(emp_id), font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    attendance_button.grid(row=1, column=0, padx=10, pady=10)

    # Salary Slip Frame
    salary_frame = tk.Frame(root, bg="#f0f8ff")
    salary_frame.pack(pady=10)

    tk.Label(salary_frame, text="Generate Salary Slip", font=("Helvetica", 12), bg="#f0f8ff", fg="#2c3e50").pack()
    entry_month = ttk.Entry(salary_frame, width=15)
    entry_month.pack(pady=5)
    salary_button = tk.Button(salary_frame, text="Generate", command=view_salary_slip, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    salary_button.pack()

    root.mainloop()
