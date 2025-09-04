from fastapi import FastAPI
from app.core.config import settings
from app.core.logger_config import loguru_logger as logger
from contextlib import asynccontextmanager
from app.core.exceptions import AppException
from app.core.excepiton_handlers import app_exception_handler, validation_exception_handler, general_exception_handler
from fastapi.exceptions import RequestValidationError
import uvicorn
from app.api.v1.auth import auth_router

@asynccontextmanager
async def lifespan(app:FastAPI):
    logger.info("Starting up application: {}", settings.PROJECT_NAME)
    yield
    logger.info("Shutting down application: {}", settings.PROJECT_NAME)

app = FastAPI(
    title = settings.PROJECT_NAME, 
    description="The api allow teams to collaborate effectively by managing users, teams and notifications",
    version= "1.0.0", 
    contact={
        "name":"Gizaw Agodo",
        "email":'gizawag123@gmail.com',
        "url": "https://yourcompany.com/support"
    }, 
    terms_of_service="www.termsofservice.com", 
    docs_url="/docs",
    redoc_url="/redoc", 
    openapi_url=f"{settings.API_VERSION_STR}/openapi.json",
    lifespan=lifespan
)



# register handlers 
app.add_exception_handler(AppException,app_exception_handler ) # type: ignore
app.add_exception_handler(RequestValidationError,validation_exception_handler ) # type: ignore
app.add_exception_handler(Exception,general_exception_handler )



app.include_router(auth_router, prefix="api/v1/auth", tags=["Auth"])

if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=(settings.ENV == "Development"), log_config=None)
