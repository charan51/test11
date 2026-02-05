"""
Workspace Model - Beanie ODM
"""
from datetime import datetime
from typing import Optional, List
from beanie import Document
from pydantic import Field
from bson import ObjectId


class Workspace(Document):
    """Workspace document model."""
    name: str  # Name of the workspace
    description: Optional[str] = None  # Description of the workspace
    created_at: datetime  # Workspace creation timestamp
    user_id: Optional[str] = None
    workspace_id: Optional[List[str]] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "workspacemanagement"
        
    class Config:
        json_schema_extra = {
            "example": {
                    "name": "example_name",
                    "description": "example_description"
                }
        }
