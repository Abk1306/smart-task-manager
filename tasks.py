
def add_task(tasks, name, priority):
    priorities = ["High", "Medium", "Low"]
    name=name.strip()
    priority=priority.strip()
    if not name:
        print("Task name cannot be empty")
        return False
    priority = priority.capitalize()

    for task in tasks:
        if task["name"].lower()==name.lower():
            print("Task already exists")
            return False

    if priority in priorities:
        task = {
            "name": name,
            "status": "Pending",
            "priority": priority
        }

        tasks.append(task)
        print("Task added successfully!")
        return True

    else:
        print("Invalid priority")
        return False

    
    
    '''
add_task(tasks,"Learn Python")
add_task(tasks,"Practice DSA")
add_task(tasks,"Learn FASTAPI")
'''

def view_task(tasks):
    '''for task in tasks:
            print(task["name"],":",task["status"])
    view_task(tasks)'''
     #for edge case(if there are no tasks initially and user chooses view function)
    if not tasks:
            print("No Tasks Available")
    #for serial numbers
    else:
        for index,task in enumerate(tasks,start=1):
                print(index,".",task["name"],":",task["status"],":",task["priority"])     


def update_task(tasks,name):
    for task in tasks:
        if task["name"]==name:
            task["status"]="Completed"
            print(task["name"],":",task["status"])
            print("Task updated successfully")
            return True
    else:
        print("Task not found")
        return False
#update_task(tasks,"Practice DSA")



def delete_task(tasks,name):
    for task in tasks:
        if task["name"]==name:
            tasks.remove(task)
            print("Task Deleted")
            return True

    else:
        print("Task not found")
        return False
#delete_task(tasks,"Practice DSA")

def search_task(tasks,name):
    for task in tasks:
        if task["name"]==name:
            print(task["name"],":",task["status"],":",task["priority"])
            break
    else:
        print("Task not found")
