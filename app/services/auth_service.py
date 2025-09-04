from app.schemas.auth import CreateUser
from sqlmodel.ext.asyncio.session import AsyncSession
from app.services.user_service import UserService
from app.core.exceptions import BadRequestException,InternalServerError
from app.models.user import User
from sqlalchemy.exc import SQLAlchemyError
from app.core.sercurity import hash_password

class AuthService:
    def __init__(self, user_service : UserService):
        self.user_service = user_service

    async def create_user(self, db:AsyncSession, user_data:CreateUser):
        try : 
            # check if the user exists on database 
            user = await self.user_service.get_user_by_email(db, user_data.email)
            if user: 
                raise BadRequestException("User with the email exists")
            
            hashed_password = hash_password(user_data.password)
            new_user = User(
                email= user_data.email, 
                username = user_data.username, 
                full_name= user_data.full_name,
                paswword_hash=hashed_password
            )
            db.add(new_user)
            await db.commit()
            await db.refresh(new_user)

        except SQLAlchemyError:
            InternalServerError("A database error occured during user creatin ")
        except:
            InternalServerError("Unknown error occured")