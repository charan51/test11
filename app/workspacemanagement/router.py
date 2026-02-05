"""
Workspace Router - FastAPI endpoints
"""
from typing import Optional
from fastapi import APIRouter, HTTPException, Query, Depends

from app.workspacemanagement.models import Workspace
from app.workspacemanagement.schemas import (
    WorkspaceCreate,
    WorkspaceUpdate,
    WorkspaceResponse,
    WorkspaceListResponse
)
from app.workspacemanagement.service import WorkspaceService
from app.core.security import get_current_user

router = APIRouter(prefix="/workspacemanagement", tags=["Workspace"])


@router.post("", response_model=WorkspaceResponse, status_code=201)
async def create_workspace(
    data: WorkspaceCreate,
    current_user: dict = Depends(get_current_user)
):
    """Create a new workspace."""
    try:
        workspace = await WorkspaceService.create(data)
        return WorkspaceResponse.model_validate(workspace)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create workspace: {str(e)}")


@router.get("", response_model=WorkspaceListResponse)
async def list_workspaces(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = Query(None),
    current_user: dict = Depends(get_current_user)
):
    """List workspaces with pagination and search."""
    try:
        items, total = await WorkspaceService.list(skip=skip, limit=limit, search=search)
        
        page = (skip // limit) + 1 if limit > 0 else 1
        pages = (total + limit - 1) // limit if limit > 0 else 1
        
        return WorkspaceListResponse(
            items=[WorkspaceResponse.model_validate(item) for item in items],
            total=total,
            page=page,
            page_size=limit,
            pages=pages
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list workspaces: {str(e)}")


@router.get("/{id}", response_model=WorkspaceResponse)
async def get_workspace(
    id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get workspace by ID."""
    workspace = await WorkspaceService.get_by_id(id)
    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    return WorkspaceResponse.model_validate(workspace)


@router.put("/{id}", response_model=WorkspaceResponse)
async def update_workspace(
    id: str,
    data: WorkspaceUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update workspace."""
    workspace = await WorkspaceService.update(id, data)
    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    return WorkspaceResponse.model_validate(workspace)


@router.delete("/{id}", status_code=204)
async def delete_workspace(
    id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete workspace."""
    deleted = await WorkspaceService.delete(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    return None
