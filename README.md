# Employee Management System

A database-driven Employee Management System built using **Python, Streamlit, and MySQL**. The application helps manage employee information through a simple web interface, with features for adding, viewing, updating, deleting, searching, and analyzing employee records.

## Overview

The Employee Management System is designed to simplify basic employee record management. It connects a Python application to a MySQL database and provides an interactive dashboard for working with employee information.

## Features

- **Dashboard:** View key employee statistics and department information.
- **Add Employees:** Register employees with their personal and professional details.
- **View Employees:** Display stored employee records.
- **Search and Filter:** Find employees using available search and department filters.
- **Update Employees:** Modify existing employee information.
- **Delete Employees:** Remove employee records.
- **Reports:** View employee-related summaries and department information.
- **CSV Export:** Export employee records for external use.

*Note: Keep only the features that are implemented and working in your current version.*

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and backend |
| Streamlit | Web application interface |
| MySQL 8.0 | Relational database |
| MySQL Connector/Python | Python–MySQL connectivity |
| Pandas | Data handling and analysis |
| Plotly | Interactive charts, if used |
| python-dotenv | Environment variable management |

## Project Structure

```text
EmployeeManagementSystem/
│
├── .streamlit/
│   └── config.toml
│
├── screenshots/
│   ├── dashboard.png
│   ├── add_employee.png
│   └── employee_records.png
│
├── app.py
├── main.py
├── database.py
├── employee.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Database Design

**Database:** `employee_management`

**Table:** `employees`

| Column | Data Type | Description |
|---|---|---|
| employee_id | INT | Primary key, auto-increment |
| name | VARCHAR(100) | Employee name |
| email | VARCHAR(100) | Unique email address |
| phone | VARCHAR(15) | Contact number |
| department | VARCHAR(50) | Employee department |
| designation | VARCHAR(50) | Job designation |
| salary | DECIMAL(10,2) | Employee salary |
| joining_date | DATE | Date of joining |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/EmployeeManagementSystem.git
```

```bash
cd EmployeeManagementSystem
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Open MySQL Workbench and execute:

```sql
CREATE DATABASE employee_management;

USE employee_management;

CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    department VARCHAR(50),
    designation VARCHAR(50),
    salary DECIMAL(10,2),
    joining_date DATE
);
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your local MySQL credentials:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=employee_management
```

**Security:** Never commit your `.env` file or expose your database password.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Application Screenshots

Add your screenshots to the `screenshots/` folder and update the image paths below.

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Add Employee

![Add Employee](screenshots/add_employee.png)

### Employee Records

![Employee Records](screenshots/employee_records.png)

## Key Concepts Demonstrated

- Python functions and modular programming
- CRUD operations (Create, Read, Update, Delete)
- Relational database design
- SQL queries and parameterized statements
- Python–MySQL database connectivity
- Environment variable management
- Data filtering and reporting
- Interactive web application development

## Future Improvements

- User authentication and role-based access control
- Employee profile management
- Department-wise advanced analytics
- Pagination for large employee datasets
- Audit logs for tracking record changes
- Deployment to a cloud hosting platform

## Author

**Nitish Kumar Sakinala**

- GitHub: [Add your GitHub profile URL](https://github.com/)
- LinkedIn: [Add your LinkedIn profile URL](https://www.linkedin.com/)

---

**Note:** This project is developed for learning and demonstration purposes. Use appropriate authentication, authorization, and security controls before deploying it in a real organization.
