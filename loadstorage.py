from abc import ABC, abstractmethod
import json
import os
from models import Task, Employee

tasks = []
employee_data = {}
file_name = "data.json"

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

    def save_data(self, data):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False)

    def load_employees(self):
        data = self.load_data()
        return data['employees']

    def load_tasks(self):
        data = self.load_data()
        return data['tasks']


    def save_employees(self ,employees):
        data = self.load_data()
        data["employees"] = {id: e.to_dict() for id, e in employees.items()}