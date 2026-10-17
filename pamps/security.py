from passlib.context import CryptContext

from pamps.config import settings

pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

SECRET_KEY = settings.security.secret_key
ALGORITHM = settings.security.algorithm

def verify_password(password, hashed_password) -> bool:
    return pwd_context.verify(password, hashed_password)

def get_password_hased(password) -> str:
    return pwd_context.hash(password)

class HashedPassword(str):
    """ Pega uma password e hashes it """
    
    @classmethod
    def __get_validators__(cls):
        yield cls.validate
        
    @classmethod
    def validate(cls, v):
        
        if not isinstance(v, str):
            raise TypeError("string required")
        
        hash_password = get_password_hased(v)
        
        return cls(hash_password)