from fastapi import APIRouter, Depends
from app.schemas.auth import CreateUser
from app.services.auth_service import AuthService
from app.core.dependencies import get_auth_service
from sqlmodel.ext.asyncio.session import AsyncSession
from app.db.session import get_session

auth_router = APIRouter()


@auth_router.post("/register")
async def create_user(
    user_data: CreateUser,
    auth_service: AuthService = Depends(get_auth_service),
    db: AsyncSession = Depends(get_session)
):
    pass
