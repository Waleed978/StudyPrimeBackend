from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class WorkExperience(Base):
    __tablename__ = "work_experience"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    company_name = Column(String, nullable=False)
    designation = Column(String, nullable=False)
    months_of_experience = Column(Integer)
    currently_working = Column(Boolean)

    student = relationship("Student", backref="work_experiences") 