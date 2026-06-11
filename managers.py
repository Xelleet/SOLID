from models import Task, Employee
from loadstorage import JSONStorage

#Open/Closed
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add(self, title, employee_id):
        new_id = max([t.id for t in self.tasks]) + 1
        task = Task(new_id, title, employee_id, 'pending')
        self.tasks.append(task)
        return {'Status': 'Added'}

    def change_status(self, task_id, new_status):
        for task in self.tasks:
            if task.id == task_id:
                task.status = new_status
                return {'Status of the task': f'Changed to {new_status}'}

        return {'Task not founded'}

    def get_by_employee(self, employee_id):
        return [task for task in self.tasks if task.employee_id == employee_id]

class EmployeeManager:
    def __init__(self):
        self.employees = []

    def add(self, name, role, salary):
        new_id = str(len(self.employees) + 1)
        employee = Employee(new_id, name, role, salary)
        self.employees.append(employee)
        return employee

    def get_employee(self, id):
        for employee in self.employees:
            if employee.id == id:
                return employee
        return {'Employee not founded'}



storage = JSONStorage('data.json')
print(storage.load_employees())