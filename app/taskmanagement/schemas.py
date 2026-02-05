from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):
    user_id: str
    title: str
    description: str | None = None
    status: str
    priority: str
    due_date: datetime | None = None
    workspace_id: str | None = None

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    priority: str | None = None
    due_date: datetime | None = None
    workspace_id: str | None = None

class TaskResponse(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    title: str
    description: str | None = None
    status: str
    priority: str
    due_date: datetime | None = None
    workspace_id: str | None = None
    created_at: datetime
    
    class Config:
        populate_by_name = True

class TaskCommentCreate(BaseModel):
    task_id: str
    user_id: str
    content: str

class TaskCommentResponse(BaseModel):
    id: str = Field(alias="_id")
    task_id: str
    user_id: str
    content: str
    created_at: datetime
    
    class Config:
        populate_by_name = True

class TaskAttachmentCreate(BaseModel):
    task_id: str
    file_name: str
    file_size: float

class TaskAttachmentResponse(BaseModel):
    id: str = Field(alias="_id")
    task_id: str
    file_name: str
    file_size: float
    created_at: datetime
    
    class Config:
        populate_by_name = True
