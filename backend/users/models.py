# User Models
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool = True
