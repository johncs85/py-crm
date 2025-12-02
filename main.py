from companies import *
from employees import *

def main_menu():
    print("\nCRM System")
    print("1. Manage Companies")
    print("2. Manage Employees")
    print("3. Quit")

    choice = input("> ")
    return choice

def companies_menu():
    print("\n--- Companies ---")
    print("1. List all companies")
    print("2. Add company")
    print("3. Update company")
    print("4. Delete company")
    print("5. Back")

    return input("> ")

def employees_menu():
    print("\n--- Employees ---")
    print("1. List all employees")
    print("2. Add employee")
    print("3. Update employee")
    print("4. Delete employee")
    print("5. Back")

    return input("> ")

def query_companies():
    while True:
        match companies_menu():
            case "1":
                if(len(list_companies()) == 0):
                    print("No companies found.")
                else:
                    for company in list_companies():
                        print(company)
            case "2":
                name = input("Name: ")
                loc = input("Location: ")
                create_company(name, loc)
            case "3":
                cid = input("Company ID: ")
                name = input("New name: ")
                loc = input("New location: ")
                update_company(cid, name, loc)
            case "4":
                delete_company(input("Company ID: "))
            case "5":
                break

def query_employees():
    while True:
        match employees_menu():
            case "1":
                if(len(list_employees()) == 0):
                    print("No employees found.")
                else:
                    for employee in list_employees():
                        print(employee)
            case "2":
                name = input("Name: ")
                age = input("Age: ")
                company = input("Employer company ID: ")
                create_employee(name, age, company)
            case "3":
                emp = input("Employee ID: ")
                name = input("New name: ")
                age = input("New age: ")
                comp = input("New company ID: ")
                update_employee(emp, name, age, comp)
            case "4":
                delete_employee(input("Employee ID: "))
            case "5":
                break

def run():
    while True:
        match main_menu():
            case "1":
                query_companies()
            case "2":
                query_employees()
            case "3":
                print("Goodbye, CRM closed!")
                break

run()
