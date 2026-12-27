
import streamlit as st
import pandas as pd
from datetime import date
import re

from employee import (
    add_employee,
    get_employees,
    search_employee,
    update_employee,
    delete_employee
)

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="EMS | HR Dashboard",
    page_icon="👨‍💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------


# ----------------------------------
# PROFESSIONAL UI DESIGN
# ----------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F7F8FC;
    color: #172033;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    max-width: 1450px;
    padding: 2rem 2.5rem 3rem 2.5rem;
}

/* Headings */
h1 {
    color: #14213D !important;
    font-size: 30px !important;
    font-weight: 750 !important;
    letter-spacing: -0.8px;
}

h2 {
    color: #172554 !important;
    font-size: 23px !important;
    font-weight: 700 !important;
}

h3 {
    color: #24324B !important;
    font-size: 18px !important;
    font-weight: 650 !important;
}

/* All regular text */
p, label, li, .stMarkdown, .stText {
    color: #344054;
    font-size: 14px;
    font-weight: 450;
    opacity: 1 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #172554 !important;
    border-right: 1px solid #263B70;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #FFFFFF !important;
    font-weight: 750 !important;
}

/* Sidebar navigation */
section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 8px;
    padding: 8px;
    margin-bottom: 4px;
    font-weight: 550;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E4E7EC;
    border-radius: 13px;
    padding: 20px 18px;
    box-shadow: 0 2px 6px rgba(16, 24, 40, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #667085 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #14213D !important;
    font-size: 27px !important;
    font-weight: 750 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #D0D5DD !important;
    border-radius: 8px !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stDateInput label,
.stSelectbox label {
    color: #344054 !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    padding: 9px 18px;
    font-weight: 650;
    transition: background 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    background: #1D4ED8;
    color: #FFFFFF !important;
    border: none;
}

/* Data tables */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #E4E7EC;
    border-radius: 10px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #E4E7EC !important;
}

/* Captions */
.stCaption {
    color: #667085 !important;
    font-size: 13px !important;
    opacity: 1 !important;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Form containers */
[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E4E7EC;
    border-radius: 12px;
    padding: 24px;
}

/* Remove excessive default top spacing */
[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# HEADER
# ----------------------------------

st.title("👨‍💼 Employee Management System")
st.caption("HR Management | Employee Records | Payroll Analytics")

st.divider()


# ----------------------------------
# LOAD EMPLOYEE DATA
# ----------------------------------

@st.cache_data(ttl=10)
def load_employees():
    return get_employees()


def refresh_data():
    load_employees.clear()


try:
    employees = load_employees()
except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()

df = pd.DataFrame(employees)

# Convert date and salary columns
if not df.empty:
    df["joining_date"] = pd.to_datetime(
        df["joining_date"], errors="coerce"
    )

    df["salary"] = pd.to_numeric(
        df["salary"], errors="coerce"
    ).fillna(0)


# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("EMS Navigation")
st.sidebar.caption("Human Resource Management")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Add Employee",
        "View Employees",
        "Update Employee",
        "Delete Employee",
        "Reports"
    ]
)

st.sidebar.divider()
st.sidebar.info("Python + MySQL + Streamlit")


# ----------------------------------
# DASHBOARD
# ----------------------------------

if menu == "Dashboard":

    st.header("Dashboard Overview")

    total_employees = len(df)

    total_departments = (
        df["department"].nunique()
        if not df.empty else 0
    )

    monthly_payroll = (
        df["salary"].sum()
        if not df.empty else 0
    )

    today = pd.Timestamp.today().normalize()

    recent_joiners = (
        df[
            (df["joining_date"] >= today - pd.Timedelta(days=30))
            & (df["joining_date"] <= today)
        ].shape[0]
        if not df.empty else 0
    )

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Employees", total_employees)
    col2.metric("Departments", total_departments)
    col3.metric("Monthly Payroll", f"₹{monthly_payroll:,.0f}")
    col4.metric("Joined in Last 30 Days", recent_joiners)

    st.divider()

    if not df.empty:

        left, right = st.columns(2)

        # DEPARTMENT CHART

        with left:

            st.subheader("Employees by Department")

            department_data = (
                df["department"]
                .fillna("Not specified")
                .value_counts()
            )

            st.bar_chart(department_data)

        # SALARY CHART

        with right:

            st.subheader("Salary Distribution")

            salary_data = df[
                df["salary"] > 0
            ].copy()

            if not salary_data.empty:
                st.bar_chart(
                    salary_data.set_index("name")["salary"]
                )
            else:
                st.info("No salary data available.")

        st.divider()

        st.subheader("Recently Joined Employees")

        recent = df.sort_values(
            "joining_date", ascending=False
        ).head(5)

        st.dataframe(
            recent,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No employee records available. Add your first employee!")


# ----------------------------------
# ADD EMPLOYEE
# ----------------------------------

elif menu == "Add Employee":

    st.header("➕ Add New Employee")

    with st.form("add_employee_form"):

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name *")
            email = st.text_input("Email Address *")
            phone = st.text_input("Phone Number")

            department = st.selectbox(
                "Department",
                [
                    "IT",
                    "HR",
                    "Finance",
                    "Marketing",
                    "Sales",
                    "Operations",
                    "Other"
                ]
            )

        with col2:
            designation = st.text_input("Designation")

            salary = st.number_input(
                "Monthly Salary (₹)",
                min_value=0.0,
                step=1000.0
            )

            joining_date = st.date_input(
                "Joining Date",
                value=date.today()
            )

        submitted = st.form_submit_button(
            "Add Employee",
            use_container_width=True
        )

        if submitted:

            if not name.strip() or not email.strip():
                st.error("Name and email are required.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Enter a valid email address.")

            elif phone and not phone.isdigit():
                st.error("Phone number must contain digits only.")

            else:

                try:

                    employee_id = add_employee(
                        name.strip(),
                        email.strip(),
                        phone.strip(),
                        department,
                        designation.strip(),
                        salary,
                        joining_date
                    )

                    refresh_data()

                    st.success(
                        f"Employee added successfully! ID: {employee_id}"
                    )

                except Exception as error:
                    st.error(f"Unable to add employee: {error}")


# ----------------------------------
# VIEW EMPLOYEES
# ----------------------------------

elif menu == "View Employees":

    st.header("📋 Employee Directory")

    if not df.empty:

        search = st.text_input(
            "Search by name, email or department"
        )

        departments = sorted(
            df["department"].dropna().unique().tolist()
        )

        selected_departments = st.multiselect(
            "Filter by Department",
            departments
        )

        filtered_df = df.copy()

        if search.strip():

            mask = (
                filtered_df["name"].astype(str).str.contains(
                    search, case=False, na=False
                )
                | filtered_df["email"].astype(str).str.contains(
                    search, case=False, na=False
                )
                | filtered_df["department"].astype(str).str.contains(
                    search, case=False, na=False
                )
            )

            filtered_df = filtered_df[mask]

        if selected_departments:

            filtered_df = filtered_df[
                filtered_df["department"].isin(selected_departments)
            ]

        st.write(f"Showing {len(filtered_df)} employees")

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Employee CSV",
            data=csv,
            file_name="employee_records.csv",
            mime="text/csv"
        )

    else:
        st.info("No employee records found.")


# ----------------------------------
# UPDATE EMPLOYEE
# ----------------------------------

elif menu == "Update Employee":

    st.header("✏️ Update Employee")

    if not df.empty:

        employee_ids = df["employee_id"].tolist()

        selected_id = st.selectbox(
            "Select Employee ID",
            employee_ids
        )

        employee = next(
            emp for emp in employees
            if emp["employee_id"] == selected_id
        )

        with st.form("update_employee_form"):

            col1, col2 = st.columns(2)

            with col1:

                name = st.text_input(
                    "Name",
                    value=employee["name"] or ""
                )

                email = st.text_input(
                    "Email",
                    value=employee["email"] or ""
                )

                phone = st.text_input(
                    "Phone",
                    value=employee["phone"] or ""
                )

                department = st.text_input(
                    "Department",
                    value=employee["department"] or ""
                )

            with col2:

                designation = st.text_input(
                    "Designation",
                    value=employee["designation"] or ""
                )

                salary = st.number_input(
                    "Salary",
                    min_value=0.0,
                    value=float(employee["salary"] or 0),
                    step=1000.0
                )

                original_date = employee["joining_date"]

                if original_date is None:
                    original_date = date.today()

                elif hasattr(original_date, "date"):
                    original_date = original_date.date()

                joining_date = st.date_input(
                    "Joining Date",
                    value=original_date
                )

            submitted = st.form_submit_button(
                "Save Changes",
                use_container_width=True
            )

            if submitted:

                if not name.strip() or not email.strip():
                    st.error("Name and email are required.")

                elif not re.fullmatch(
                    r"[^@\s]+@[^@\s]+\.[^@\s]+",
                    email.strip()
                ):
                    st.error("Enter a valid email address.")

                else:

                    try:

                        result = update_employee(
                            selected_id,
                            name.strip(),
                            email.strip(),
                            phone.strip(),
                            department.strip(),
                            designation.strip(),
                            salary,
                            joining_date
                        )

                        refresh_data()

                        if result:
                            st.success("Employee updated successfully!")
                        else:
                            st.info("No changes were made.")

                    except Exception as error:
                        st.error(f"Update failed: {error}")

    else:
        st.info("No employees available to update.")


# ----------------------------------
# DELETE EMPLOYEE
# ----------------------------------

elif menu == "Delete Employee":

    st.header("🗑️ Delete Employee")

    if not df.empty:

        selected_id = st.selectbox(
            "Select Employee ID",
            df["employee_id"].tolist()
        )

        employee = next(
            emp for emp in employees
            if emp["employee_id"] == selected_id
        )

        st.warning(
            f"You are about to delete {employee['name']}."
        )

        confirm = st.checkbox(
            "I understand this action cannot be easily undone."
        )

        if st.button(
            "Delete Employee",
            type="primary",
            disabled=not confirm
        ):

            try:

                result = delete_employee(selected_id)

                refresh_data()

                if result:
                    st.success("Employee deleted successfully!")
                    st.rerun()
                else:
                    st.error("Employee not found.")

            except Exception as error:
                st.error(f"Delete failed: {error}")

    else:
        st.info("No employees available to delete.")


# ----------------------------------
# REPORTS
# ----------------------------------

elif menu == "Reports":

    st.header("📊 Employee Reports")

    if not df.empty:

        # MONTHLY JOINING REPORT

        st.subheader("Monthly Employee Joining Report")

        report_df = df.dropna(
            subset=["joining_date"]
        ).copy()

        if not report_df.empty:

            report_df["month"] = (
                report_df["joining_date"].dt.to_period("M").astype(str)
            )

            monthly_report = (
                report_df.groupby("month")
                .size()
                .reset_index(name="Employees Joined")
            )

            st.bar_chart(
                monthly_report.set_index("month")
            )

            st.dataframe(
                monthly_report,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No joining date information available.")

        st.divider()

        # DEPARTMENT REPORT

        st.subheader("Department Salary Report")

        department_report = (
            df.groupby("department", dropna=False)
            .agg(
                Employee_Count=("employee_id", "count"),
                Total_Salary=("salary", "sum"),
                Average_Salary=("salary", "mean")
            )
            .reset_index()
        )

        st.dataframe(
            department_report,
            use_container_width=True,
            hide_index=True
        )

        # DOWNLOAD REPORT

        st.download_button(
            "Download Department Report",
            data=department_report.to_csv(index=False),
            file_name="department_report.csv",
            mime="text/csv"
        )

    else:
        st.info("Add employees to generate reports.")


# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption(
    "Employee Management System | Built with Python, MySQL and Streamlit"
)
