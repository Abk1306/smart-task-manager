
import json

tasks = [
    {
        "name": "Learn Python",
        "status": "Pending",
        "priority": "High"
    }
]

with open("tasks.json", "w") as file:
    json.dump(tasks, file, indent=4)

print("Tasks saved successfully!")
