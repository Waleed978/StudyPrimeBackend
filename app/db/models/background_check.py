from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class BackgroundCheck(Base):
    __tablename__ = "background_checks"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    has_immigration_history = Column(Boolean)
    has_medical_condition = Column(Boolean)
    visa_refused = Column(Boolean)
    criminal_record = Column(Boolean)

    student = relationship("Student", backref="background_checks") 