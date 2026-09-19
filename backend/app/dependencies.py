import os 
import jwt 
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session 
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from app.database import get_db 
from app.models import User 


bearer_scheme = HTTPBearer() 

def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), 
        db: Session = Depends(get_db)
) -> User: 

    token = credentials.credentials 

    secret_key = os.environ["JWT_SECRET_KEY"] 
    algorithm = os.getenv("JWT_ALGORITHM", "HS256") 

    try: 
        payload = jwt.decode(
            token, 
            secret_key, 
            algorithms=[algorithm]
        )

        user_id = payload.get("sub") 

        if user_id is None: 
            raise HTTPException(
                status_code=410, 
                detail="Invalid token"
            )

        user_id = int(user_id) 

    except ExpiredSignatureError: 
        raise HTTPException(
            status_code=401, 
            detail="Token has expired" 
        )

    except (InvalidTokenError, ValueError): 
        raise HTTPException(
            status_code=401, 
            detail="Invalid token" 
        )

    user = db.query(User).filter(User.id == user_id).first()

    if user is None: 
        raise HTTPException(
            status_code=401, 
            detail="User not found"
        )

    return user 