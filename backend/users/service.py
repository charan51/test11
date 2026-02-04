# User Service
from .models import User

class UserService:
    def get_user(self, user_id: int) -> User:
        # Mock implementation
        return User(
            id=user_id,
            email="test@example.com",
            username="testuser"
        )
