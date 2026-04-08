import streamlit as st
from employee_module import (
    Employee, Manager, Intern,
    validate_inputs, get_salary_category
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
    options=["Regular Employee", "Manager", "Intern"]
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
            st.write(f"**Management Allowance:** RM {result.get('management_allowance', 0):,.2f}")
        elif employee_type == "Intern":
            st.write(f"**University:** {university}")
            st.write(f"**Transport Allowance:** RM {result.get('transport_allowance', 0):,.2f}")
        
        st.markdown("### Salary Calculation")
        st.write(f"**Basic Salary:** RM {result['basic_salary']:,.2f}")
        st.write(f"**Total Bonus:** RM {result['bonus']:,.2f}")
        
        st.markdown("### Deductions")
        deductions = result['deductions']
        st.write(f"**EPF (11%):** RM {deductions['epf']:,.2f}")
        st.write(f"**SOCSO:** RM {deductions['socso']:,.2f}")
        st.write(f"**Tax (8%):** RM {deductions['tax']:,.2f}")
        st.write(f"**Total Deductions:** RM {deductions['total']:,.2f}")
        
        if special_adjustment != 0:
            if special_adjustment > 0:
                st.write(f"**Special Allowance:** +RM {special_adjustment:,.2f}")
            else:
                st.write(f"**Special Deduction:** RM {abs(special_adjustment):,.2f}")
        
        st.markdown("### Final Result")
        st.success(f"**NET SALARY: RM {result['net_salary']:,.2f}**")
        
        category = get_salary_category(result['net_salary'])
        st.info(f"**Salary Category:** {category}")
        
    except ValueError as ve:
        st.error(f"Input Error: {str(ve)}")
    except Exception as e:
        st.error(f"Unexpected Error: {str(e)}")
else:
    st.info("Enter employee details and click 'Calculate Salary' to see results")

st.markdown("---")
st.caption("DFK50083 Python Programming | Problem Based Assignment")
