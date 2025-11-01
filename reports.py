from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd
from tkinter import messagebox
from db_connection import get_db_connection

def generate_salary_slip(emp_id, month):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT e.name, s.basic, s.allowances, s.deductions, s.net_salary FROM employees e JOIN salaries s ON e.emp_id = s.emp_id WHERE e.emp_id=%s AND s.month=%s", (emp_id, month))
    data = cursor.fetchone()
    if data:
        filename = f"salary_slip_{emp_id}_{month}.pdf"
        c = canvas.Canvas(filename, pagesize=letter)
        c.drawString(100, 750, f"Salary Slip for {data[0]} - {month}")
        c.drawString(100, 700, f"Basic: {data[1]}")
        c.drawString(100, 680, f"Allowances: {data[2]}")
        c.drawString(100, 660, f"Deductions: {data[3]}")
        c.drawString(100, 640, f"Net Salary: {data[4]}")
        c.save()
        messagebox.showinfo("Success", f"Salary slip for {month} generated as {filename}!")
    else:
        messagebox.showerror("Error", "No salary data found for the selected month.")
    db.close()

def generate_excel_report():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT e.name, d.dept_name, p.position_name, s.net_salary FROM employees e JOIN departments d ON e.dept_id = d.dept_id JOIN positions p ON e.position_id = p.position_id JOIN salaries s ON e.emp_id = s.emp_id")
    data = cursor.fetchall()
    df = pd.DataFrame(data, columns=["Name", "Department", "Position", "Net Salary"])
    df.to_excel("employee_report.xlsx", index=False)
    messagebox.showinfo("Success", "Excel report generated as employee_report.xlsx!")
    db.close()
