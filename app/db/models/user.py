from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    user_type = Column(String, nullable=False)  # 'consultant', 'admin', 'student'

    consultant = relationship("Consultant", back_populates="user", uselist=False)
    admin = relationship("Admin", back_populates="user", uselist=False) 