
import json

try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)
        print(tasks)
except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("Json error")
