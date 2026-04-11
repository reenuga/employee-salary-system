import streamlit as st
from employee_module import (
    Employee, Manager, Intern,
    validate_inputs, get_salary_category,
    format_currency
)

st.set_page_config(
    page_title="Employee Salary Management System",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Employee Salary & Bonus Management System")
st.markdown("---")

st.subheader("📋 Employee Information")

name = st.text_input("Employee Name", placeholder="Enter employee name")

employee_type = st.selectbox(
    "Employee Type",
    options=["Employee", "Manager", "Intern"]  # ✅ CHANGED HERE
)

salary = st.number_input("Basic Salary (RM)", min_value=0.0, step=100.0, format="%.2f")

performance_rating = st.selectbox(
    "Performance Rating (1-5)",
    options=[1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
)

attendance = st.number_input("Attendance Percentage (%)", min_value=0.0, max_value=100.0, step=1.0)

team_size = 0
university = ""

if employee_type == "Manager":
    team_size = st.number_input("Team Size (number of people managed)", min_value=0, step=1)
elif employee_type == "Intern":
    university = st.text_input("University Name", placeholder="Enter university name")

special_adjustment = st.number_input("Special Adjustment (RM)", value=0.0, step=50.0)

calculate_button = st.button("Calculate Salary", type="primary")

st.markdown("---")
st.subheader("📊 Salary Breakdown")

if calculate_button:
    try:
        validate_inputs(name, salary, performance_rating, attendance)
        
        if employee_type == "Manager":
            employee = Manager(name, salary, performance_rating, attendance, team_size)
            st.success(f"Processing Manager: {name}")
        elif employee_type == "Intern":
            employee = Intern(name, salary, performance_rating, attendance, university)
            st.success(f"Processing Intern: {name}")
        else:
            employee = Employee(name, salary, performance_rating, attendance)
            st.success(f"Processing Employee: {name}")
        
        result = employee.calculate_net_salary(special_adjustment)
        
        st.markdown("### Employee Details")
        st.write(f"**Name:** {result['name']}")
        st.write(f"**Type:** {employee_type}")
        
        if employee_type == "Manager":
            st.write(f"**Team Size:** {team_size} members")
            st.write(f"**Management Allowance:** {format_currency(result.get('management_allowance', 0))}")
        elif employee_type == "Intern":
            st.write(f"**University:** {university}")
            st.write(f"**Transport Allowance:** {format_currency(result.get('transport_allowance', 0))}")
        
        st.markdown("### Salary Calculation")
        st.write(f"**Basic Salary:** {format_currency(result['basic_salary'])}")
        st.write(f"**Total Bonus:** {format_currency(result['bonus'])}")
        
        st.markdown("### Deductions")
        deductions = result['deductions']
        st.write(f"**EPF (11%):** {format_currency(deductions['epf'])}")
        st.write(f"**SOCSO:** {format_currency(deductions['socso'])}")
        st.write(f"**Tax (8%):** {format_currency(deductions['tax'])}")
        st.write(f"**Total Deductions:** {format_currency(deductions['total'])}")
        
        if special_adjustment != 0:
            if special_adjustment > 0:
                st.write(f"**Special Allowance:** +{format_currency(special_adjustment)}")
            else:
                st.write(f"**Special Deduction:** {format_currency(abs(special_adjustment))}")
        
        st.markdown("---")
        st.subheader("📈 Summary")
        
        st.markdown("### Final Result")
        st.success(f"**NET SALARY: {format_currency(result['net_salary'])}**")
        
        category = get_salary_category(result['net_salary'])
        st.info(f"**Salary Category:** {category}")
        
    except ValueError as ve:
        st.error(f"Input Error: {str(ve)}")
    except Exception as e:
        st.error(f"Unexpected Error: {str(e)}")
else:
    st.info("Enter employee details and click 'Calculate Salary' to see results")

st.markdown("---")
