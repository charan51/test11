from datetime import datetime
from beanie import PydanticObjectId
from app.usermanagement.models import User, Role, UserRole
from app.usermanagement.schemas import UserCreate, UserUpdate
from app.taskmanagement.models import Task
from app.taskmanagement.service import TaskService
from app.workspacemanagement.models import Workspace
from app.workspacemanagement.service import WorkspaceService
from app.apigateway.models import APIKey
from app.apigateway.service import APIKeyService
from app.notificationmanagement.models import Notification
from app.notificationmanagement.service import NotificationService
from app.auth.models import PasswordReset, Session
from app.auth.service import PasswordResetService, SessionService

class UserService:
    @staticmethod
    async def create(data: UserCreate) -> User:
        user = User(**data.dict())
        await user.insert()
        return user

    @staticmethod
    async def get_by_id(id: str) -> User | None:
        return await User.get(PydanticObjectId(id))

    @staticmethod
    async def get_all(skip: int = 0, limit: int = 100) -> list[User]:
        return await User.find_all().skip(skip).limit(limit).to_list()

    @staticmethod
    async def update(id: str, data: UserUpdate) -> User | None:
        user = await User.get(PydanticObjectId(id))
        if user:
            update_data = data.dict(exclude_unset=True)
            update_data["updated_at"] = datetime.utcnow()
            await user.update({"$set": update_data})
        return user

    @staticmethod
    async def delete(id: str) -> bool:
        user = await User.get(PydanticObjectId(id))
        if user:
            await user.delete()
            return True
        return False

    @staticmethod
    async def get_tasks_for_user(user_id: str) -> list[Task]:
        return await TaskService.get_by_user_id(user_id)

    @staticmethod
    async def get_workspaces_for_user(user_id: str) -> list[Workspace]:
        return await WorkspaceService.get_by_user_id(user_id)

    @staticmethod
    async def get_apikeys_for_user(user_id: str) -> list[APIKey]:
        return await APIKeyService.get_by_user_id(user_id)

    @staticmethod
    async def get_notifications_for_user(user_id: str) -> list[Notification]:
        return await NotificationService.get_by_user_id(user_id)

    @staticmethod
    async def get_passwordresets_for_user(user_id: str) -> list[PasswordReset]:
        return await PasswordResetService.get_by_user_id(user_id)

    @staticmethod
    async def get_sessions_for_user(user_id: str) -> list[Session]:
        return await SessionService.get_by_user_id(user_id)
