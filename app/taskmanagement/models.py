from beanie import Document, PydanticObjectId
from pydantic import Field
from datetime import datetime

class Task(Document):
    user_id: PydanticObjectId
    title: str
    description: str | None = None
    status: str
    priority: str
    due_date: datetime | None = None
    workspace_id: PydanticObjectId | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "tasks"

class TaskComment(Document):
    task_id: PydanticObjectId
    user_id: PydanticObjectId
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "task_comments"

class TaskAttachment(Document):
    task_id: PydanticObjectId
    file_name: str
    file_size: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "task_attachments"
