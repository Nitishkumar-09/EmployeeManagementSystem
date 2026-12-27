
from database import test_connection
from employee import (
    add_employee,
    get_employees,
    update_employee,
    delete_employee,
    search_employee
)


def display_employees(employees):

    if not employees:
        print("\nNo employees found.")
        return

    for emp in employees:
        print("\n------------------------------")
        print("Employee ID:", emp["employee_id"])
        print("Name:", emp["name"])
        print("Email:", emp["email"])
        print("Phone:", emp["phone"])
        print("Department:", emp["department"])
        print("Designation:", emp["designation"])
        print("Salary:", emp["salary"])
        print("Joining Date:", emp["joining_date"])
        print("------------------------------")


def main():

    test_connection()

    while True:

        print("\n====== EMPLOYEE MANAGEMENT SYSTEM ======")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                print("\n--- ADD EMPLOYEE ---")

                name = input("Enter Name: ")
                email = input("Enter Email: ")
                phone = input("Enter Phone: ")
                department = input("Enter Department: ")
                designation = input("Enter Designation: ")
                salary = float(input("Enter Salary: "))
                joining_date = input("Enter Joining Date (YYYY-MM-DD): ")

                employee_id = add_employee(
                    name, email, phone, department,
                    designation, salary, joining_date
                )

                print("\nEmployee Added Successfully!")
                print("Employee ID:", employee_id)

            elif choice == "2":

                print("\n--- EMPLOYEE DETAILS ---")

                employees = get_employees()

                display_employees(employees)

            elif choice == "3":

                keyword = input("\nEnter name, email or department: ")

                employees = search_employee(keyword)

                display_employees(employees)

            elif choice == "4":

                print("\n--- UPDATE EMPLOYEE ---")

                employee_id = int(input("Enter Employee ID: "))

                employees = search_employee("")

                employee = next(
                    (emp for emp in employees
                     if emp["employee_id"] == employee_id),
                    None
                )

                if employee is None:
                    print("Employee ID not found.")
                    continue

                print("Leave a field blank to keep its existing value.")

                name = input(f"Name [{employee['name']}]: ") or employee["name"]
                email = input(f"Email [{employee['email']}]: ") or employee["email"]
                phone = input(f"Phone [{employee['phone']}]: ") or employee["phone"]
                department = input(f"Department [{employee['department']}]: ") or employee["department"]
                designation = input(f"Designation [{employee['designation']}]: ") or employee["designation"]
                salary_input = input(f"Salary [{employee['salary']}]: ")
                salary = float(salary_input) if salary_input else employee["salary"]

                date_input = input(
                    f"Joining Date [{employee['joining_date']}]: "
                )
                joining_date = date_input if date_input else employee["joining_date"]

                result = update_employee(
                    employee_id, name, email, phone,
                    department, designation, salary, joining_date
                )

                print("Employee updated successfully!" if result else
                      "No changes were made.")

            elif choice == "5":

                print("\n--- DELETE EMPLOYEE ---")

                employee_id = int(input("Enter Employee ID: "))

                confirm = input(
                    "Are you sure you want to delete this employee? (yes/no): "
                )

                if confirm.lower() == "yes":

                    result = delete_employee(employee_id)

                    if result:
                        print("Employee Deleted Successfully!")
                    else:
                        print("Employee ID not found.")

                else:
                    print("Deletion cancelled.")

            elif choice == "6":

                print("\nThank you for using Employee Management System!")
                break

            else:

                print("Invalid choice. Please select 1-6.")

        except ValueError:
            print("Invalid input. Check your number, salary or date.")

        except Exception as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
