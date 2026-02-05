"""
Workspace Service - Business logic layer
"""
from typing import List, Optional
from beanie import PydanticObjectId
from beanie.operators import In, RegEx

from app.workspacemanagement.models import Workspace
from app.workspacemanagement.schemas import WorkspaceCreate, WorkspaceUpdate



class WorkspaceService:
    """Service class for Workspace operations."""
    
    @staticmethod
    async def create(data: WorkspaceCreate) -> Workspace:
        """
        Create a new workspace.
        
        Args:
            data: Workspace creation data
            
        Returns:
            Created workspace
            
        Raises:
            ValueError: If validation fails
        """
        workspace = Workspace(**data.model_dump())
        await workspace.insert()
        return workspace
    
    @staticmethod
    async def get_by_id(id: str) -> Optional[Workspace]:
        """
        Get workspace by ID.
        
        Args:
            id: Workspace ID
            
        Returns:
            Workspace if found, None otherwise
        """
        try:
            return await Workspace.get(PydanticObjectId(id))
        except Exception:
            return None
    
    @staticmethod
    async def list(
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None
    ) -> tuple[List[Workspace], int]:
        """
        List workspaces with pagination.
        
        Args:
            skip: Number of items to skip
            limit: Maximum number of items to return
            search: Optional search query
            
        Returns:
            Tuple of (workspace list, total count)
        """
        query = {}
        
        if search:
            # Search across text fields
            query = {"$or": [{"id": RegEx(search, "i")}, {"name": RegEx(search, "i")}, {"description": RegEx(search, "i")}]}
        
        items = await Workspace.find(query).skip(skip).limit(limit).to_list()
        total = await Workspace.find(query).count()
        
        return items, total
    
    @staticmethod
    async def update(id: str, data: WorkspaceUpdate) -> Optional[Workspace]:
        """
        Update workspace.
        
        Args:
            id: Workspace ID
            data: Update data
            
        Returns:
            Updated workspace if found, None otherwise
        """
        workspace = await WorkspaceService.get_by_id(id)
        if not workspace:
            return None
        
        update_data = data.model_dump(exclude_unset=True)
        if update_data:
            await workspace.set(update_data)
        
        return workspace
    
    @staticmethod
    async def delete(id: str) -> bool:
        """
        Delete workspace.
        
        Args:
            id: Workspace ID
            
        Returns:
            True if deleted, False if not found
        """
        workspace = await WorkspaceService.get_by_id(id)
        if not workspace:
            return False
        
        await workspace.delete()
        return True
    
    @staticmethod
    async def exists(id: str) -> bool:
        """
        Check if workspace exists.
        
        Args:
            id: Workspace ID
            
        Returns:
            True if exists, False otherwise
        """
        return await WorkspaceService.get_by_id(id) is not None
