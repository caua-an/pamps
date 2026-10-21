""" token absed auth """

from datetime import datetime, timedelta
from typing import Callable, Optional, Union


from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from pydantic import BaseModel
from sqlmodel import Session, select

from pamps.config import settings
from pamps.db import engine
from pamps.models.user import User
from pamps.security import verify_password

SECRET_KEY = settings.security.secret_key
ALGORITHM = settings.security.algorithm 

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

class Token(BaseModel):
    access_token : str
    refresh_token : str
    token_type : str

class RefreshToken(BaseModel):
    refresh_token : str

class TokenData(BaseModel):
    username: Optional[str] = None
    
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """ Cria um token JWT a partir dos dados do usuário """
    
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(datetime.timezone.utc) + expires_delta
    else:
        expire = datetime.now(datetime.timezone.utc) + timedelta(minutes=15)
    
    to_encode.update({"exp": expire, "scope": "access_token"})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt
    