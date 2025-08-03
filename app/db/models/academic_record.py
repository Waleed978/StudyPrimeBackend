from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class AcademicRecord(Base):
    __tablename__ = "academic_records"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    level = Column(String)
    degree_type = Column(String)
    specialisation = Column(String)
    grading_scheme = Column(String)
    grade_value = Column(String)
    graduation_year = Column(Integer)
    has_backlogs = Column(Boolean)
    naac_accreditation = Column(String)
    university_name = Column(String)

    student = relationship("Student", backref="academic_records") 