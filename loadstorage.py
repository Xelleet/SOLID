from abc import ABC, abstractmethod
import json
import os
from models import Task, Employee

#Dependency Inversion
class DataStorage(ABC):
    @abstractmethod
    def load_employees(self):
        pass
    @abstractmethod
    def load_tasks(self):
        pass
    @abstractmethod
    def save_employees(self ,employees):
        pass

class JSONStorage(DataStorage):
    def __init__(self, filepath):
        self.filepath = filepath

    def load_data(self):
        if not os.path.exists(self.filepath):
            return {"employees": {}, "tasks": []}

        with open(self.filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    def save_employee(self, employee_data):
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                current_data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            current_data = {"employees": [], "tasks": []}

        current_data['employees'].append(employee_data)

        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(current_data, f, ensure_ascii=False, indent=2)

    def save_task(self, task_data):
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                current_data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            current_data = {"employees": [], "tasks": []}

        current_data['tasks'].append(task_data)

        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(current_data, f, ensure_ascii=False, indent=2)

    def update_task(self, task_id, updates):
        data = self.load_data()

        for task in data['tasks']:
            if task['id'] == task_id:
                task.update(updates)
                break

        self.save_data(data)

    def load_employees(self):
        data = self.load_data()
        return data['employees']

    def load_tasks(self):
        data = self.load_data()
        return data['tasks']


    def save_employees(self ,employees):
        data = self.load_data()
        data["employees"] = {id: e.to_dict() for id, e in employees.items()}

    def save_data(self, data):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)