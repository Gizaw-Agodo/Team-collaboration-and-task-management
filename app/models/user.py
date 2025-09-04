from sqlmodel import SQLModel,Field
from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime, timezone
from enum import Enum

class Role(str, Enum):
    admin = "admin"
    project_manager = "project_manager"
    member = "member"

class User(SQLModel, table = True):

    #uniqueId 
    id : Optional[UUID] = Field(primary_key= True, unique=True, index= True, default_factory=uuid4)

    #basic info 
    email : str = Field(unique= True, nullable=False, max_length=100)
    username: str = Field(nullable= False , index=True , max_length= 50)
    full_name: Optional[str] = Field(default = None, max_length=100)

    # security 
    paswword_hash: str = Field(nullable=False)
    role: Role = Field(default=Role.member)
    
    #status 
    is_active: bool = Field(default=True)
    is_verified:bool = Field(default=False)
    
    #timestamps
    create_at:datetime = Field(default_factory= lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda:datetime.now(timezone.utc))   