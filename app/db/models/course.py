from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id", ondelete="CASCADE"))
    course_name = Column(String)
    duration_year = Column(Integer)
    pre_reqs = Column(String)

    program = relationship("Program", back_populates="courses")
    intakes = relationship("Intake", back_populates="course")
    scholarships = relationship("Scholarship", back_populates="course")
    qualification_requirements = relationship("QualificationRequirement", back_populates="course")
    assessment_modes = relationship("AssessmentMode", back_populates="course")
    language_requirements = relationship("LanguageRequirement", back_populates="course")
    language_waivers = relationship("LanguageWaiver", back_populates="course") 