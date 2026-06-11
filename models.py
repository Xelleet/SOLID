class Employee:
    def __init__(self, id, name, role, salary):
        self.id = id
        self.name = name
        self.role = role
        self.salary = salary

class Task:
    def __init__(self, id, title, employee_id, status):
        self.id = id
        self.title = title
        self.employee_id = employee_id
        self.status = status