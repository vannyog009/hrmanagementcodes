import matplotlib.pyplot as plt
from db_connection import get_db_connection

def plot_department_distribution():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT d.dept_name, COUNT(e.emp_id) FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id GROUP BY d.dept_name")
    data = cursor.fetchall()
    depts = [row[0] for row in data]
    counts = [row[1] for row in data]
    plt.bar(depts, counts)
    plt.title("Department-wise Employee Distribution")
    plt.show()
    db.close()
