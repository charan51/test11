from beanie import Document, PydanticObjectId
from pydantic import Field
from datetime import datetime

class User(Document):
    email: str
    name: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool
    role: str
    avatar: str | None = None

    class Settings:
        name = "users"

class Role(Document):
    name: str

    class Settings:
        name = "roles"

class UserRole(Document):
    user_id: PydanticObjectId
    role_id: PydanticObjectId

    class Settings:
        name = "user_roles"
