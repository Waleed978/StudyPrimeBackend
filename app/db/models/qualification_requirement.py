from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class QualificationRequirement(Base):
    __tablename__ = "qualification_requirements"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"))
    criteria = Column(String)

    course = relationship("Course", back_populates="qualification_requirements") 