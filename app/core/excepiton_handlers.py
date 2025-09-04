from fastapi import Request
from app.core.exceptions import AppException
from app.core.logger_config import loguru_logger as logger
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

async def app_exception_handler(request : Request, exc:AppException):
    logger.error(f'Eror: {exc.detail} | Path: {request.url}')
    return JSONResponse(
        status_code= exc.status_code,
        content = {
            "status" : exc.status_code,
            "detail" : exc.detail
        }
    )

async def validation_exception_handler(request : Request, exc: RequestValidationError):
    logger.warning(f'Warning : {exc.errors()} | Path : {request.url} ')
    return JSONResponse(
        status_code=422, 
        content= {
            "status": 422, 
            "detail" : str(exc.errors()), 
        }
    )

async def general_exception_handler(request: Request, exc:Exception):
    logger.exception(f'Unhandled err {exc} | path : {request.url}')
    return JSONResponse(
        status_code=500, 
        content= {
            "status" : 500, 
            "detail" : "Internal server error"
        }
    )
