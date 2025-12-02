from db import get_connection

def create_employee(name, age, company_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO employees (name, age, company_id) VALUES (%s, %s, %s)",
        [name, age, company_id]
    )
    connection.commit()
    cursor.close()
    connection.close()

def list_employees():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT employees.id, employees.name, employees.age, companies.name
        FROM employees
        LEFT JOIN companies ON employees.company_id = companies.id
    """)
    all_employees = cursor.fetchall()
    cursor.close()
    connection.close()
    return all_employees

def update_employee(emp_id, name, age, company_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE employees SET name=%s, age=%s, company_id=%s WHERE id=%s",
        [name, age, company_id, emp_id]
    )
    connection.commit()
    cursor.close()
    connection.close()

def delete_employee(emp_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM employees WHERE id=%s", [emp_id])
    connection.commit()
    cursor.close()
    connection.close()

# print employees
# print(list_employees())
