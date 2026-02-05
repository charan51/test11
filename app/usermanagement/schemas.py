from pydantic import BaseModel, Field
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    name: str | None = None
    is_active: bool
    role: str
    avatar: str | None = None

class UserUpdate(BaseModel):
    name: str | None = None
    is_active: bool | None = None
    role: str | None = None
    avatar: str | None = None

class UserResponse(BaseModel):
    id: str = Field(alias="_id")
    email: str
    name: str | None = None
    created_at: datetime
    is_active: bool
    role: str
    avatar: str | None = None

    class Config:
        populate_by_name = True

class RoleCreate(BaseModel):
    name: str

class RoleResponse(BaseModel):
    id: str = Field(alias="_id")
    name: str

    class Config:
        populate_by_name = True

class UserRoleCreate(BaseModel):
    user_id: str
    role_id: str

class UserRoleResponse(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    role_id: str

    class Config:
        populate_by_name = True
