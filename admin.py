import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import get_db_connection
import mysql.connector

def show_admin_dashboard(admin_id):
    def view_employees():
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT emp_id, name, email, dept_id, position_id FROM employees")
        employees = cursor.fetchall()
        employees_window = tk.Toplevel()
        employees_window.title("All Employees")
        employees_window.geometry("600x400")
        for emp in employees:
            tk.Label(employees_window, text=f"ID: {emp[0]}, Name: {emp[1]}, Email: {emp[2]}, Dept: {emp[3]}, Position: {emp[4]}").pack(pady=5)
        db.close()

    def approve_leave(leave_id):
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("UPDATE leaves SET status='Approved' WHERE leave_id=%s", (leave_id,))
        db.commit()
        messagebox.showinfo("Success", "Leave approved!")
        db.close()
        show_pending_leaves()

    def reject_leave(leave_id):
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("UPDATE leaves SET status='Rejected' WHERE leave_id=%s", (leave_id,))
        db.commit()
        messagebox.showinfo("Success", "Leave rejected!")
        db.close()
        show_pending_leaves()

    def show_pending_leaves():
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT l.leave_id, e.name, l.start_date, l.end_date, l.reason FROM leaves l JOIN employees e ON l.emp_id = e.emp_id WHERE l.status = 'Pending'")
        leaves = cursor.fetchall()
        leaves_window = tk.Toplevel()
        leaves_window.title("Pending Leaves")
        leaves_window.geometry("600x400")
        for leave in leaves:
            frame = tk.Frame(leaves_window)
            frame.pack(pady=5, fill=tk.X)
            tk.Label(frame, text=f"ID: {leave[0]}, Name: {leave[1]}, Dates: {leave[2]} to {leave[3]}, Reason: {leave[4]}").pack(side=tk.LEFT)
            tk.Button(frame, text="Approve", command=lambda lid=leave[0]: approve_leave(lid), bg="#2ecc71", fg="white").pack(side=tk.RIGHT, padx=5)
            tk.Button(frame, text="Reject", command=lambda lid=leave[0]: reject_leave(lid), bg="#e74c3c", fg="white").pack(side=tk.RIGHT)
        db.close()

    def mark_attendance_admin():
        def submit_attendance():
            emp_name = var_emp_name.get()
            date = entry_date.get()
            status = var_status.get()
            db = get_db_connection()
            cursor = db.cursor()
            cursor.execute("SELECT emp_id FROM employees WHERE name=%s", (emp_name,))
            emp = cursor.fetchone()
            if emp:
                emp_id = emp[0]
                cursor.execute("INSERT INTO attendance (emp_id, date, status) VALUES (%s, %s, %s)", (emp_id, date, status))
                db.commit()
                messagebox.showinfo("Success", "Attendance marked successfully!")
            else:
                messagebox.showerror("Error", "Employee not found!")
            db.close()
            attendance_window.destroy()

        attendance_window = tk.Toplevel()
        attendance_window.title("Mark Attendance")
        attendance_window.geometry("400x250")

        tk.Label(attendance_window, text="Employee Name:").pack(pady=5)
        var_emp_name = tk.StringVar()
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT name FROM employees")
        employees = [emp[0] for emp in cursor.fetchall()]
        db.close()
        dropdown = ttk.Combobox(attendance_window, textvariable=var_emp_name, values=employees)
        dropdown.pack(pady=5)

        tk.Label(attendance_window, text="Date (YYYY-MM-DD):").pack(pady=5)
        entry_date = ttk.Entry(attendance_window)
        entry_date.pack(pady=5)

        tk.Label(attendance_window, text="Status:").pack(pady=5)
        var_status = tk.StringVar(value="Present")
        ttk.Radiobutton(attendance_window, text="Present", variable=var_status, value="Present").pack()
        ttk.Radiobutton(attendance_window, text="Absent", variable=var_status, value="Absent").pack()

        submit_button = tk.Button(attendance_window, text="Submit", command=submit_attendance, bg="#3498db", fg="white")
        submit_button.pack(pady=10)

    def generate_excel_report():
        import pandas as pd
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT e.name, d.dept_name, p.position_name, s.net_salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id JOIN positions p ON e.position_id = p.position_id JOIN salaries s ON e.emp_id = s.emp_id")
        data = cursor.fetchall()
        df = pd.DataFrame(data, columns=["Name", "Department", "Position", "Net Salary"])
        df.to_excel("employee_report.xlsx", index=False)
        messagebox.showinfo("Success", "Excel report generated as employee_report.xlsx!")
        db.close()

    # Main Admin Dashboard Window
    root = tk.Tk()
    root.title("Admin Dashboard")
    root.geometry("600x400")
    root.configure(bg="#f0f8ff")

    # Title
    tk.Label(root, text="Admin Dashboard", font=("Helvetica", 16, "bold"), bg="#f0f8ff", fg="#2c3e50").pack(pady=10)

    # Buttons Frame
    buttons_frame = tk.Frame(root, bg="#f0f8ff")
    buttons_frame.pack(pady=20)

    # View Employees Button
    employees_button = tk.Button(buttons_frame, text="View Employees", command=view_employees, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    employees_button.grid(row=0, column=0, padx=10, pady=10)

    # Pending Leaves Button
    leaves_button = tk.Button(buttons_frame, text="Pending Leaves", command=show_pending_leaves, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    leaves_button.grid(row=0, column=1, padx=10, pady=10)

    # Mark Attendance Button
    attendance_button = tk.Button(buttons_frame, text="Mark Attendance", command=mark_attendance_admin, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    attendance_button.grid(row=1, column=0, padx=10, pady=10)

    # Generate Reports Button
    reports_button = tk.Button(buttons_frame, text="Generate Reports", command=generate_excel_report, font=("Helvetica", 12), bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
    reports_button.grid(row=1, column=1, padx=10, pady=10)

    root.mainloop()
