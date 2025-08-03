from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Scholarship(Base):
    __tablename__ = "scholarships"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"))
    criteria = Column(String)
    discount_fixed = Column(Numeric)
    discount_percent = Column(Numeric)
    submission_type = Column(String)
    discount_duration_type = Column(String)

    course = relationship("Course", back_populates="scholarships") 