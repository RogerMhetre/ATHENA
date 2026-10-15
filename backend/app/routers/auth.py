from fastapi import APIRouter, Depends, HTTPException 
from sqlalchemy.orm import Session 

from app.database import get_db 
from app.models import User
from app.schemas import UserCreate, UserLogin
from app.security import hash_password, verify_password, create_access_token
from app.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"]) 


@router.post("/register") 
def register(
    user: UserCreate, 
    db: Session = Depends(get_db) 
):  

    existing_user = db.query(User).filter(
        (User.username == user.username) | (User.email == user.email)
    ).first() 

    if existing_user: 
        raise HTTPException(
            status_code=400, 
            detail="Username or email already exists" 
        )

    new_user = User( 
        username=user.username, 
        email=user.email, 
        password_hash = hash_password(user.password) 
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user) 

    return { 
        "message": "Username registered successfully", 
        "user_id": new_user.id, 
        "username": new_user.username,
        "email": new_user.email
    }


@router.post("/login")
def login( 
    user: UserLogin, 
    db: Session = Depends(get_db)
): 
    existing_user = db.query(User).filter(
        User.username == user.username
    ).first() 

    if not existing_user: 
        raise HTTPException( 
            status_code=401, 
            detail="Invalid username or password" 
        )

    if not verify_password(
        user.password, 
        existing_user.password_hash
    ): 
        raise HTTPException( 
            status_code=401, 
            detail="Invalid username or password" 
        )

    access_token = create_access_token(existing_user.id)

    return { 
        "message": "Login successful", 
        "access_token": access_token, 
        "token_type": "bearer", 
        "user_id": existing_user.id,
        "username": existing_user.username
    }


@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)): 
    return { 
        "user_id": current_user.id,    
        "username": current_user.username, 
        "email": current_user.email
    }