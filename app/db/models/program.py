from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Program(Base):
    __tablename__ = "programs"
    id = Column(Integer, primary_key=True, index=True)
    campus_id = Column(Integer, ForeignKey("campuses.id", ondelete="CASCADE"))
    level = Column(String)
    type = Column(String)

    campus = relationship("Campus", back_populates="programs")
    courses = relationship("Course", back_populates="program") 