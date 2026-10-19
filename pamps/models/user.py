# orm: sqlmodel
from sqlmodel import Field, SQLModel
from pamps.security import HashedPassword
from typing import Optional
from pydantic import BaseModel

# modelo da tabela USER
class User(SQLModel, table=True):
    
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False)
    username: str = Field(unique=True, nullable=False)
    # por enquanto nao vai ter upload de img, avatar vai ser um url 
    avatar: Optional[str] = None
    bio: Optional[str] = None
    password: str 
    
    
    
class UserResponse(BaseModel):
    
    username: str
    avatar: Optional[str] = None
    bio: Optional[str] = None
    
    
class UserRequest(BaseModel):
    
    username: str
    email: str
    password: str
    avatar: Optional[str] = None
    bio: Optional[str] = None