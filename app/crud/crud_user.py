from sqlalchemy.orm import Session
from app.db.models.user import User
from app.schemas.user import UserCreate
# from app.utils.hashing import hash_password, verify_password


def get_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()

def create_user(db: Session, user_in: UserCreate):
    # hashed_pw = hash_password(user_in.password)
    db_user = User(
        username=user_in.username,
        password_hash=user_in.password,  # Store plain password for now
        user_type=user_in.user_type
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, username: str, password: str):
    user = get_by_username(db, username)
    # if not user or not verify_password(password, str(user.password_hash)):
    if not user or password != str(user.password_hash):  # Simple password comparison for now
        return None
    return user 