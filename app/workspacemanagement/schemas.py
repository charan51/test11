"""
Workspace Schemas - Pydantic models for validation
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class WorkspaceCreate(BaseModel):
    """Schema for creating Workspace."""
    name: str
    description: Optional[str] = None
    created_at: datetime
    user_id: Optional[str] = None
    workspace_id: Optional[List[str]] = []
    
    class Config:
        json_schema_extra = {
            "example": {
                    "name": "example_name",
                    "description": "example_description"
                }
        }


class WorkspaceUpdate(BaseModel):
    """Schema for updating Workspace."""
    name: Optional[str] = None
    description: Optional[str] = None
    created_at: Optional[datetime] = None
    user_id: Optional[str] = None
    workspace_id: Optional[List[str]] = None


class WorkspaceResponse(BaseModel):
    """Schema for Workspace response."""
    id: str
    name: str
    description: str
    created_at: datetime
    user_id: Optional[str] = None
    workspace_id: List[str] = []
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class WorkspaceListResponse(BaseModel):
    """Schema for paginated Workspace list."""
    items: List[WorkspaceResponse]
    total: int
    page: int
    page_size: int
    pages: int
