from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class LanguageWaiver(Base):
    __tablename__ = "language_waivers"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"))
    study_gap = Column(Numeric)
    last_qualification_type = Column(String)
    cgpa = Column(Numeric)
    hsc_total_marks = Column(Numeric)
    hsc_english_marks = Column(Numeric)
    special_conditions = Column(String)

    course = relationship("Course", back_populates="language_waivers") 