# employee_module.py
# Module containing classes and functions for Salary Management System

class Employee:
    """Parent class for all employees"""
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage):
        """Initialize Employee with 4 attributes"""
        self.name = name
        self.basic_salary = basic_salary
        self.performance_rating = performance_rating
        self.attendance_percentage = attendance_percentage
    
    def calculate_bonus(self):
        """Calculate bonus based on performance rating and attendance"""
        # Performance bonus
        if self.performance_rating >= 4.5:
            performance_bonus = self.basic_salary * 0.20
        elif self.performance_rating >= 3.5:
            performance_bonus = self.basic_salary * 0.10
        elif self.performance_rating >= 2.5:
            performance_bonus = self.basic_salary * 0.05
        else:
            performance_bonus = 0
        
        # Attendance bonus
        if self.attendance_percentage >= 95:
            attendance_bonus = self.basic_salary * 0.03
        elif self.attendance_percentage >= 85:
            attendance_bonus = self.basic_salary * 0.01
        else:
            attendance_bonus = 0
        
        return performance_bonus + attendance_bonus
    
    def calculate_deductions(self, total_bonus):
        """Calculate EPF, SOCSO, and tax deductions"""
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
        """Function overloading: with or without special adjustment"""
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
    """Subclass for Manager - demonstrates inheritance"""
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage, team_size):
        super().__init__(name, basic_salary, performance_rating, attendance_percentage)
        self.team_size = team_size
        self.management_allowance = 500
    
    def calculate_bonus(self):
        """Override - Managers get 20% higher bonus"""
        base_bonus = super().calculate_bonus()
        return base_bonus * 1.2
    
    def calculate_net_salary(self, special_adjustment=0):
        """Override - Include management allowance"""
        result = super().calculate_net_salary(special_adjustment)
        result['management_allowance'] = self.management_allowance
        result['team_size'] = self.team_size
        result['net_salary'] += self.management_allowance
        return result


class Intern(Employee):
    """Subclass for Intern - demonstrates inheritance"""
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage, university):
        super().__init__(name, basic_salary, performance_rating, attendance_percentage)
        self.university = university
        self.transport_allowance = 150
    
    def calculate_bonus(self):
        """Override - Interns get 50% of normal bonus"""
        base_bonus = super().calculate_bonus()
        return base_bonus * 0.5
    
    def calculate_net_salary(self, special_adjustment=0):
        """Override - Include transport allowance"""
        result = super().calculate_net_salary(special_adjustment)
        result['transport_allowance'] = self.transport_allowance
        result['university'] = self.university
        result['net_salary'] += self.transport_allowance
        return result


class Freelancer(Employee):
    """Subclass for Freelancer - demonstrates inheritance"""
    
    def __init__(self, name, basic_salary, performance_rating, attendance_percentage, projects_completed):
        super().__init__(name, basic_salary, performance_rating, attendance_percentage)
        self.projects_completed = projects_completed
        self.project_bonus = projects_completed * 50
    
    def calculate_bonus(self):
        """Override - Freelancers get project bonus"""
        base_bonus = super().calculate_bonus()
        return base_bonus + self.project_bonus
    
    def calculate_net_salary(self, special_adjustment=0):
        """Override - Include project bonus"""
        result = super().calculate_net_salary(special_adjustment)
        result['projects_completed'] = self.projects_completed
        result['project_bonus'] = self.project_bonus
        return result


# Function 1: Validate inputs
def validate_inputs(name, salary, rating, attendance):
    """Validate user inputs - throws exception if invalid"""
    if not name or name.strip() == "":
        raise ValueError("Employee name cannot be empty")
    
    if salary <= 0:
        raise ValueError("Basic salary must be greater than 0")
    
    if rating < 1 or rating > 5:
        raise ValueError("Performance rating must be between 1 and 5")
    
    if attendance < 0 or attendance > 100:
        raise ValueError("Attendance percentage must be between 0 and 100")
    
    return True


# Function 2: Get salary category
def get_salary_category(net_salary):
    """Determine salary category based on net salary"""
    if net_salary >= 5000:
        return "High Income"
    elif net_salary >= 3000:
        return "Middle Income"
    elif net_salary >= 1500:
        return "Low Income"
    else:
        return "Entry Level"