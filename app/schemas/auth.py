from pydantic import BaseModel

class CreateUser(BaseModel):
    email: str
    password: str
    username: str 
    full_name: str