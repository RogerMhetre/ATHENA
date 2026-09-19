import os 
from datetime import datetime, timedelta, timezone
import jwt 
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended() 


def hash_password(password: str) -> str: 
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool: 
    return password_hash.verify(password, hashed_password)

def create_access_token(user_id: int) -> str: 
    secret_key = os.environ["JWT_SECRET_KEY"] 
    algorithm = os.getenv("JWT_ALGORITHM", "HS256")
    expire_minutes = int(
        os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "30")
    )

    expire = datetime.now(timezone.utc) + timedelta( 
        minutes=expire_minutes
    )

    payload = { 
        "sub": str(user_id), 
        "exp": expire
    }

    return jwt.encode(
        payload, 
        secret_key, 
        algorithm=algorithm
    )