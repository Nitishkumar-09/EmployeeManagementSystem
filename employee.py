
from database import get_connection


# CREATE: Add Employee
def add_employee(name, email, phone, department,
                 designation, salary, joining_date):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO employees
        (name, email, phone, department,
         designation, salary, joining_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        name, email, phone, department,
        designation, salary, joining_date
    )

    try:
        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid

    finally:
        cursor.close()
        connection.close()


# READ: Display All Employees
def get_employees():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = "SELECT * FROM employees ORDER BY employee_id"

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# SEARCH: Search Employee
def search_employee(keyword):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT * FROM employees
            WHERE name LIKE %s
            OR email LIKE %s
            OR department LIKE %s
        """

        value = f"%{keyword}%"

        cursor.execute(query, (value, value, value))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# UPDATE: Update Employee
def update_employee(employee_id, name, email, phone,
                    department, designation, salary, joining_date):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE employees
        SET name = %s,
            email = %s,
            phone = %s,
            department = %s,
            designation = %s,
            salary = %s,
            joining_date = %s
        WHERE employee_id = %s
    """

    values = (
        name, email, phone, department,
        designation, salary, joining_date,
        employee_id
    )

    try:
        cursor.execute(query, values)
        connection.commit()

        return cursor.rowcount

    finally:
        cursor.close()
        connection.close()


# DELETE: Delete Employee
def delete_employee(employee_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = "DELETE FROM employees WHERE employee_id = %s"

        cursor.execute(query, (employee_id,))

        connection.commit()

        return cursor.rowcount

    finally:
        cursor.close()
        connection.close()
