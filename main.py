
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from enum import Enum
from sqlalchemy.orm import Session

from database import get_db, engine, Base
import models


# Create FastAPI application FIRST
app = FastAPI(
    title="Smart Task Manager API",
    description="Backend API for managing daily tasks",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)







# -------------------------
# ENUMS
# -------------------------

class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TaskStatus(str, Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"


# -------------------------
# PYDANTIC MODELS
# -------------------------

class TaskCreate(BaseModel):
    name: str = Field(min_length=3)
    priority: Priority = Priority.MEDIUM


class TaskUpdate(BaseModel):
    name: str = Field(min_length=3)
    status: TaskStatus
    priority: Priority


class TaskResponse(BaseModel):
    id: int
    name: str
    status: TaskStatus
    priority: Priority


# -------------------------
# HOME ENDPOINT
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Task Manager API"
    }


# -------------------------
# GET ALL TASKS
# -------------------------

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    priority: Priority | None = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Task)

    if priority is not None:
        query = query.filter(
            models.Task.priority == priority.value
        )

    return query.all()


# -------------------------
# GET TASK BY ID
# -------------------------

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# -------------------------
# CREATE TASK
# -------------------------

@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=201
)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = models.Task(
        name=task.name,
        status=TaskStatus.PENDING.value,
        priority=task.priority.value
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# -------------------------
# UPDATE TASK
# -------------------------

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    updated_task: TaskUpdate,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.name = updated_task.name
    task.status = updated_task.status.value
    task.priority = updated_task.priority.value

    db.commit()
    db.refresh(task)

    return task


# -------------------------
# DELETE TASK
# -------------------------

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {
        "message": "Task deleted successfully"
    }


'''
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db, engine, Base
import models
Base.metadata.create_all(bind=engine)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from enum import Enum


app = FastAPI(
    title="Smart Task Manager API",
    description="Backend API for managing daily tasks",
    version="1.0.0"
)


# -------------------------
# ENUMS
# -------------------------

class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TaskStatus(str, Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"


# -------------------------
# DATABASE (TEMPORARY)
# -------------------------

# Currently using an in-memory list.
# Later, we will replace this with PostgreSQL.
'''
tasks = [
    {
        "id": 1,
        "name": "Learn Python",
        "status": "Pending",
        "priority": "High"
    },
    {
        "id": 2,
        "name": "Learn FastAPI",
        "status": "Pending",
        "priority": "Medium"
    }
]
'''

# -------------------------
# PYDANTIC MODELS
# -------------------------

# Model for creating a task
class TaskCreate(BaseModel):
    name: str = Field(min_length=3)
    priority: Priority = Priority.MEDIUM


# Model for updating a task
class TaskUpdate(BaseModel):
    name: str = Field(min_length=3)
    status: TaskStatus
    priority: Priority


# Model for API responses
class TaskResponse(BaseModel):
    id: int
    name: str
    status: TaskStatus
    priority: Priority


# -------------------------
# HOME ENDPOINT
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Task Manager API"
    }


# -------------------------
# GET ALL TASKS
# -------------------------


@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    priority: Priority | None = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Task)

    if priority is not None:
        query = query.filter(
            models.Task.priority == priority.value
        )

    return query.all()


# -------------------------
# GET TASK BY ID
# -------------------------

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# -------------------------
# CREATE TASK
# -------------------------

@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=201
)
def create_task(task: TaskCreate):

    new_task = task.model_dump(mode="json")

    new_id = max(
        (task["id"] for task in tasks),
        default=0
    ) + 1

    new_task["id"] = new_id
    new_task["status"] = TaskStatus.PENDING.value

    tasks.append(new_task)

    return new_task


# -------------------------
# UPDATE TASK
# -------------------------

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated_task: TaskUpdate):

    for task in tasks:
        if task["id"] == task_id:

            task["name"] = updated_task.name
            task["status"] = updated_task.status.value
            task["priority"] = updated_task.priority.value

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# -------------------------
# DELETE TASK
# -------------------------

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:

            tasks.remove(task)

            return {
                "message": "Task deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

'''

















'''
from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return{
        "message":"Welcome to Smart Task Manager API"
    }
'''

#GET method
'''
from fastapi import FastAPI
tasks = [
    {"name": "Learn Python", "status": "Pending"},
    {"name": "Learn FastAPI", "status": "Pending"}
]
app=FastAPI()
@app.get("/tasks")
def get_tasks():
    return tasks
'''


#POST endpoint
'''
from pydantic import BaseModel, Field
from fastapi import FastAPI
from enum import Enum

app = FastAPI()

tasks = [
    {"name": "Learn Python", "status": "Pending"},
    {"name": "Learn FastAPI", "status": "Pending"}
]

class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"

class Task(BaseModel):
    name: str = Field(min_length=3)
    priority: Priority = Field(default="Medium")

@app.get("/tasks")
def get_tasks():
    return tasks
    
@app.post("/tasks",status_code=201)
def create_task(task: Task):
    new_task = task.model_dump()
    tasks.append(new_task)

    return {
        "message": "Task created successfully",
        "task": new_task
    }

'''


'''
from fastapi import FastAPI

app = FastAPI()

tasks = [
    {"id": 1, "name": "Learn Python", "status": "Pending"},
    {"id": 2, "name": "Learn FastAPI", "status": "Pending"}
]

#To get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


#To extract required task with id
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    rasi HTTPException(
    status_code=404,
    detail="Task Not Found"
    )
    '''


#PUT
'''
from fastapi import FastAPI
from pydantic import BaseModel,Field
from enum import Enum

app=FastAPI()

tasks = [
    {"id": 1, "name": "Learn Python", "status": "Pending"},
    {"id": 2, "name": "Learn FastAPI", "status": "Pending"}
]

class TaskUpdate(BaseModel):
    name: str
    status: str

@app.put("/tasks/{task_id}")
def task_update(task_id: int, updated_task: TaskUpdate):

    for task in tasks:
        if task["id"] == task_id:
            task["name"] = updated_task.name
            task["status"] = updated_task.status

            return {
                "message": "Task updated successfully",
                "task": task
            }

    raise HTTPException(
    status_code=404,
    detail="Task Not Found"
    )
    '''


#DELETE
'''
from fastapi import FastAPI,HTTPException 
app=FastAPI()
tasks = [
    {"id": 1, "name": "Learn Python", "status": "Pending"},
    {"id": 2, "name": "Learn FastAPI", "status": "Pending"}
]
@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
    for task in tasks:
        if task["id"]==task_id:
            tasks.remove(task)
            return{
                "message":"Task deleted successfully"
            }
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
'''

#Response Model
'''
from fastapi import FastAPI
from pydantic import BaseModel
from enum import Enum

app = FastAPI()


class Priority(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


tasks = [
    {
        "id": 1,
        "name": "Learn Python",
        "status": "Pending",
        "priority": "High",
        "internal_note": "Created during testing"
    },
    {
        "id": 2,
        "name": "Learn FastAPI",
        "status": "Pending",
        "priority": "Medium"
    }
]


# Response model
class TaskResponse(BaseModel):
    id: int
    name: str
    status: str
    priority: Priority


# GET all tasks
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    return tasks


# GET one task
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return {"message": "Task not found"}

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(priority: Priority | None = None):
    if priority is None:
        return tasks

    return [
        task for task in tasks
        if task["priority"] == priority.value
    ]
    '''


