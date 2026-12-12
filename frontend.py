"""
tasks=["Learn python functions","Practice coding","Build task manager"]
for task in tasks:
    print(task)
"""

'''
tasks=[]
new_input=input("Enter a new task:\n")
tasks.append(new_input)
new_input=input("Enter a new task:\n")
tasks.append(new_input)
new_input=input("Enter a new task:\n")
tasks.append(new_input)
for task in tasks:
    print(task)
    '''

'''
tasks=[]
new_input=input("Enter a new task:\n")
while new_input!="stop":
    tasks.append(new_input)
    new_input=input("Enter a new task:\n")
    
for index,task in enumerate(tasks,start=1):
    print("\nYour Tasks:")
    print(index,task)


def add_task(new_input):
    print("Task added:")
    print(new_input)
add_task("Learn Python")


def add_task(new_input):
    print("Task added:")
    return new_input
result=add_task("Learn Python")
print(result)
'''
'''
tasks = []
def add_task(new_input):
    tasks.append(new_input)

new_input=input("Enter a task:\n")
while new_input!="stop":
    add_task(new_input)
    new_input=input("Enter a task:\n")  

print("\nYour Tasks:")
for index,task in enumerate(tasks,start=1):
    
    print(index,task)
    '''


'''
task={
    "name":"Practice Python",
    "status":"Pending",
    "priority":"Medium",
    "category":"Programming"
}
print(task["name"])
print(task["priority"])
task["priority"]="High"
task["status"]="Completed"
for key,value in task.items():
    print(key,":",value)
    '''

'''
task={
    "name":"ML",
    "status":"Pending",
    "priority":"High"
}
task["Category"]="AI"
task["status"]="completed"
for key,value in task.items():
    print(key,":",value)
    '''

'''
task1={
    "name":"Python",
    "status":"Pending"
}
task2={
    "name":"FastAPI",
    "status":"Completed"
}
tasks=[task1,task2]
print(tasks[0]["name"])
for task in tasks:
    for key,value in task.items():
        print(key,":",value)
        '''


#REMOVE
'''
tasks = ["Python", "FastAPI", "SQL", "HTML"]
tasks.remove("SQL")
tasks.pop(2)
print(tasks)
'''

#IN Operator
'''
tasks = ["Python", "FastAPI", "SQL"]
print("Python" in tasks)
print("Java" in tasks)
if("Java" not in tasks):
    print("Task not found")
'''

'''
tasks=["AI","ML","DBMS"]
dele=input("Enter a task to delete: ")
if dele in tasks:
    tasks.remove(dele)
    print("Task Deleted")
else:
    print("Task not found")
print(tasks)
'''

#UPDATE a task
'''
tasks = [
    {"name": "Python", "status": "Pending"},
    {"name": "FastAPI", "status": "Pending"}
]
update=input("Enter a task to Update: ")
for task in tasks:
    if task["name"]==update:
        task["status"]="Completed"
        print("Task Updated")
        break
    
else:
    print("Task not found")
print(tasks)
'''

#view_task()
'''
tasks = [
    {"name": "Learn Python", "status": "Pending"},
    {"name": "Practice DSA", "status": "Completed"},
    {"name": "Learn FastAPI", "status": "Pending"}
]
def view_task(tasks):
    for task in tasks:
        print(task["name"],":",task["status"])
view_task(tasks)
'''

#add_task()
'''
tasks=[]
def add_task(tasks,name):
    task={
        "name":name,
        "status":"Pending"
    }
    tasks.append(task)
add_task(tasks,"Learn Python")
add_task(tasks,"Practice DSA")
print(tasks)
'''



#Final Operations
from storage import load_tasks, save_tasks
from tasks import add_task, view_task, update_task, delete_task, search_task
tasks = load_tasks()

print("Choose 1 for adding")
print("Choose 2 for view")
print("Choose 3 for update")
print("Choose 4 for delete")
print("Choose 5 for exiting")
print("Choose 6 for searching")
while True:
    
    try:
        choice=int(input("Enter you choice: "))
    except ValueError:
        print("Enter a valid choise")
        continue
    if choice==1:
        name=input("Enter task name: ")
        priority=input("Enter Priority: ")
        result=add_task(tasks,name,priority)
        if result==True:
            save_tasks(tasks)
        #print("1.Add Task Selected")
        
    elif choice==2:
        view_task(tasks)
        #print("View Tasks Selected")
        
    elif choice==3:
        name=input("Enter task to update: ")
        result=update_task(tasks,name)
        if result==True:
            save_tasks(tasks)
        #print("Exiting....")
    elif choice==4:
        name=input("Enter task to delete: ")
        result=delete_task(tasks,name)
        if result==True:
            save_tasks(tasks)

    elif choice==5:
        print("Exiting....")
        break

    elif choice==6:
        name=input("Enter task to search for: ")
        search_task(tasks,name)

    else:
        print("Invalid Choice")

