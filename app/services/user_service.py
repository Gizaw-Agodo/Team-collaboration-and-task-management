from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from app.models.user import User
from app.core.exceptions import NotFoundException

class UserService():
    async def get_user_by_email(self, db: AsyncSession, email: str):
        statement = select(User).where(User.email == email)
        found_user = await db.exec(statement)
        user = found_user.first()
        if not user : 
            raise NotFoundException("User not found")
        return user


