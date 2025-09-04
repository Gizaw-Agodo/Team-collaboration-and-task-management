from app.services.auth_service import AuthService
from app.services.user_service import UserService
from fastapi import Depends


def get_user_service() -> UserService:
    return UserService()


def get_auth_service(
    user_service: UserService = Depends(get_user_service),
) -> AuthService:
    return AuthService(user_service)
