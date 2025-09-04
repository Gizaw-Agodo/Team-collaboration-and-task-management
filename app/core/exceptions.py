from fastapi import HTTPException

class AppException(HTTPException):
    def __init__(self, status_code : int ,detail:str ):
        super().__init__(status_code, detail)

class NotFoundException(AppException):
    def __init__(self, detail: str = "Resouce not found"):
        super().__init__(404, detail)

class UnauthorizedException(AppException):
    def __init__(self, detail:str = "Unauthorized"):
        super().__init__(401, detail = detail)

class BadRequestException(AppException):
    def __init__(self, detail : str = "Bad request"):
        super().__init__(403, detail)

class InternalServerError(AppException):
    def __init__(self, detail: str = "Internal server error"):
        super().__init__(status_code=500, detail=detail)
