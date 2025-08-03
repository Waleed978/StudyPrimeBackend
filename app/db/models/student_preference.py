from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class StudentPreference(Base):
    __tablename__ = "student_preferences"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    preferred_country = Column(String)
    preferred_intake = Column(String)
    preferred_degree = Column(String)
    preferred_course = Column(String)

    student = relationship("Student", backref="student_preferences") 