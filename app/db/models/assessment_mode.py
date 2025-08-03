from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class AssessmentMode(Base):
    __tablename__ = "assessment_modes"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"))
    mode_name = Column(String)
    mode_detail = Column(String)

    course = relationship("Course", back_populates="assessment_modes") 