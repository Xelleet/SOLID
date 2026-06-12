from models import Task, Employee
from loadstorage import JSONStorage

#Open/Closed
class TaskManager:
    def __init__(self, filepath):
        self.storage = JSONStorage(filepath)
        self.tasks = JSONStorage(self.storage.filepath).load_tasks()

    def add(self, title, employee_id):
        new_id = max([t['id'] for t in self.tasks]) + 1 if self.tasks else 1
        task = Task(new_id, title, employee_id, 'pending')
        storage.save_task(task.__dict__)

    def update(self, id, updates):
        storage.update_task(id, updates)

    def get_by_employee(self, employee_id):
        return [task for task in self.tasks if task.employee_id == employee_id]

class EmployeeManager:
    def __init__(self, filepath):
        self.filepath = filepath
        self.employees = JSONStorage(self.filepath).load_employees()

    def add(self, name, role, salary):
        new_id = str(len(self.employees) + 1)
        employee = Employee(new_id, name, role, salary)
        JSONStorage(self.filepath).save_employee(
            {
                "id": employee.id,
                "name": employee.name,
                "role": employee.role,
                "salary": employee.salary,
            }
        )
        return employee

    def get_employee(self, id):
        for employee in self.employees:
            if employee.id == id:
                return employee
        return {'Employee not founded'}



storage = JSONStorage('data.json')
tasks = TaskManager(storage.filepath)
employees = EmployeeManager(storage.filepath)
tasks.update(2, {
    "title": "totally new title",
    "status": "pedning"
})