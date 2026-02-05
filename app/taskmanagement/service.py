from datetime import datetime
from beanie import PydanticObjectId
from app.taskmanagement.models import Task, TaskComment, TaskAttachment
from app.taskmanagement.schemas import TaskCreate, TaskUpdate
from app.core.models import User
from app.core.service import UserService
from app.workspacemanagement.models import Workspace
from app.workspacemanagement.service import WorkspaceService

class TaskService:
    @staticmethod
    async def create(data: TaskCreate) -> Task:
        # Validate User
        user = await UserService.get_by_id(data.user_id)
        if not user:
            raise ValueError(f"User {data.user_id} not found")
        # Validate Workspace
        if data.workspace_id:
            workspace = await WorkspaceService.get_by_id(data.workspace_id)
            if not workspace:
                raise ValueError(f"Workspace {data.workspace_id} not found")
        task = Task(**data.dict())
        await task.insert()
        return task

    @staticmethod
    async def get_by_id(id: str) -> Task | None:
        return await Task.get(PydanticObjectId(id))

    @staticmethod
    async def get_all(skip: int = 0, limit: int = 100) -> list[Task]:
        return await Task.find_all().skip(skip).limit(limit).to_list()

    @staticmethod
    async def update(id: str, data: TaskUpdate) -> Task | None:
        task = await Task.get(PydanticObjectId(id))
        if task:
            update_data = data.dict(exclude_unset=True)
            if 'workspace_id' in update_data:
                workspace = await WorkspaceService.get_by_id(update_data['workspace_id'])
                if not workspace:
                    raise ValueError(f"Workspace {update_data['workspace_id']} not found")
            update_data["updated_at"] = datetime.utcnow()
            await task.update({"$set": update_data})
        return task

    @staticmethod
    async def delete(id: str) -> bool:
        task = await Task.get(PydanticObjectId(id))
        if task:
            await task.delete()
            return True
        return False
