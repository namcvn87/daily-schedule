from pydantic import BaseModel
from datetime import date, time
from uuid import UUID

class UserBase(BaseModel):
    username: str
    display_name: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: UUID
    class Config:
        from_attributes = True

class TaskBase(BaseModel):
    title: str
    description: str | None = None
    task_date: date
    start_time: time
    end_time: time
    progress: int = 0
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: int
    user_id: UUID
    class Config:
        from_attributes = True

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    task_date: date | None = None
    start_time: time | None = None
    end_time: time | None = None
    progress: int | None = None
    completed: bool | None = None

    class Config:
        from_attributes = True


class TaskWithUser(Task):
    user: UserResponse

    class Config:
        from_attributes = True
