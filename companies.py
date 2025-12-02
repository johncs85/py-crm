from db import get_connection

def create_company(name, location):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO companies (name, location) VALUES (%s, %s)",
        [name, location]
    )
    connection.commit()
    cursor.close()
    connection.close()

def list_companies():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM companies")
    all_companies = cursor.fetchall()
    cursor.close()
    connection.close()
    return all_companies

def update_company(company_id, name, location):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE companies SET name=%s, location=%s WHERE id=%s",
        [name, location, company_id]
    )
    connection.commit()
    cursor.close()
    connection.close()

def delete_company(company_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("DELETE FROM companies WHERE id=%s", [company_id])
    connection.commit()
    cursor.close()
    connection.close()

# print companies
# print(list_companies())
