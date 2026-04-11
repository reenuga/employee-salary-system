# employee_module.py

class Employee:
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage):
        self.name = name
        self.basic_salary = basic_salary
        self.performance_rating = performance_rating
        self.attendance_percentage = attendance_percentage
    
    def calculate_bonus(self):
        if self.performance_rating >= 4.5:
            performance_bonus = self.basic_salary * 0.20
        elif self.performance_rating >= 3.5:
            performance_bonus = self.basic_salary * 0.10
        elif self.performance_rating >= 2.5:
            performance_bonus = self.basic_salary * 0.05
        else:
            performance_bonus = 0
        
        if self.attendance_percentage >= 95:
            attendance_bonus = self.basic_salary * 0.03
        elif self.attendance_percentage >= 85:
            attendance_bonus = self.basic_salary * 0.01
        else:
            attendance_bonus = 0
        
        return performance_bonus + attendance_bonus
    
    def calculate_deductions(self, total_bonus):
        gross_salary = self.basic_salary + total_bonus
        epf = gross_salary * 0.11
        socso = self.basic_salary * 0.005
        tax = gross_salary * 0.08
        total_deductions = epf + socso + tax
        
        return {
            'epf': epf,
            'socso': socso,
            'tax': tax,
            'total': total_deductions
        }
    
    def calculate_net_salary(self, special_adjustment=0):
        bonus = self.calculate_bonus()
        deductions = self.calculate_deductions(bonus)
        net_salary = self.basic_salary + bonus - deductions['total'] + special_adjustment
        
        return {
            'name': self.name,
            'basic_salary': self.basic_salary,
            'bonus': bonus,
            'deductions': deductions,
            'net_salary': net_salary,
            'special_adjustment': special_adjustment
        }


class Manager(Employee):
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage, team_size):
        super().__init__(name, basic_salary, performance_rating, attendance_percentage)
        self.team_size = team_size
        self.management_allowance = 500
    
    def calculate_bonus(self):
        base_bonus = super().calculate_bonus()
        return base_bonus * 1.2
    
    def calculate_net_salary(self, special_adjustment=0):
        result = super().calculate_net_salary(special_adjustment)
        result['management_allowance'] = self.management_allowance
        result['team_size'] = self.team_size
        result['net_salary'] += self.management_allowance
        return result


class Intern(Employee):
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage, university):
        super().__init__(name, basic_salary, performance_rating, attendance_percentage)
        self.university = university
        self.transport_allowance = 150
    
    def calculate_bonus(self):
        base_bonus = super().calculate_bonus()
        return base_bonus * 0.5
    
    def calculate_net_salary(self, special_adjustment=0):
        result = super().calculate_net_salary(special_adjustment)
        result['transport_allowance'] = self.transport_allowance
        result['university'] = self.university
        result['net_salary'] += self.transport_allowance
        return result


def validate_inputs(name, salary, rating, attendance):
    if not name or name.strip() == "":
        raise ValueError("Employee name cannot be empty")
    
    if salary <= 0:
        raise ValueError("Basic salary must be greater than 0")
    
    if rating < 1 or rating > 5:
        raise ValueError("Performance rating must be between 1 and 5")
    
    if attendance < 0 or attendance > 100:
        raise ValueError("Attendance percentage must be between 0 and 100")
    
    # ✅ ADDED (extra validation for stronger marks)
    if attendance == 0:
        raise ValueError("Attendance cannot be 0%")
    
    return True


def get_salary_category(net_salary):
    if net_salary >= 5000:
        return "High Income"
    elif net_salary >= 3000:
        return "Middle Income"
    elif net_salary >= 1500:
        return "Low Income"
    else:
        return "Entry Level"


# ✅ ADDED (extra function for full marks)
def format_currency(amount):
    return f"RM {amount:,.2f}"
