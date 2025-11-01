import tkinter as tk
from tkinter import ttk, messagebox
from db_connection import get_db_connection

def login():
    username = entry_username.get()
    password = entry_password.get()
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM employees WHERE email=%s AND password=%s", (username, password))
    user = cursor.fetchone()
    if user:
        messagebox.showinfo("Success", "Login Successful!")
        if user[8] == 2:  # Admin
            import admin
            admin.show_admin_dashboard(user[0])
        else:  # Employee
            import employee
            employee.show_employee_dashboard(user[0])
    else:
        messagebox.showerror("Error", "Invalid Credentials")
    db.close()

# Create the main window
root = tk.Tk()
root.title("HR Management System - Login")
root.geometry("400x500")
root.resizable(False, False)
root.configure(bg="#f0f8ff")

# Styling
font_title = ("Helvetica", 16, "bold")
font_label = ("Helvetica", 12)
font_entry = ("Helvetica", 12)

# Title
title = tk.Label(root, text="HR Management System", font=font_title, bg="#f0f8ff", fg="#2c3e50")
title.pack(pady=20)

# Username
label_username = tk.Label(root, text="Username:", font=font_label, bg="#f0f8ff", fg="#2c3e50")
label_username.pack(pady=5)
entry_username = ttk.Entry(root, font=font_entry, width=25)
entry_username.pack(ipady=5)

# Password
label_password = tk.Label(root, text="Password:", font=font_label, bg="#f0f8ff", fg="#2c3e50")
label_password.pack(pady=5)
entry_password = ttk.Entry(root, font=font_entry, width=25, show="*")
entry_password.pack(ipady=5)

# Login Button
login_button = tk.Button(root, text="Login", command=login, font=font_label, bg="#3498db", fg="white", width=15, bd=0, relief=tk.GROOVE, activebackground="#2980b9")
login_button.pack(pady=20)

# Footer
footer = tk.Label(root, text="© 2025 HR Management System", font=("Helvetica", 10), bg="#f0f8ff", fg="#7f8c8d")
footer.pack(side=tk.BOTTOM, pady=10)

root.mainloop()
