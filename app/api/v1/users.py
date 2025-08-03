from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserRead, UserLogin, UserLoginResponse
from app.crud import crud_user
from app.core.security import create_access_token, verify_access_token
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from typing import Any

router = APIRouter()

def get_db():
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/users/login")

@router.post("/register", response_model=UserRead)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    if crud_user.get_by_username(db, user_in.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    user = crud_user.create_user(db, user_in)
    return user

@router.post("/login", response_model=UserLoginResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud_user.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = create_access_token({"sub": user.username, "user_id": user.id, "user_type": user.user_type})
    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "user": user
    }

@router.get("/me", response_model=UserRead)
def get_me(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    payload = verify_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = crud_user.get_by_username(db, payload["sub"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user 