from sqlalchemy import Column, Integer, String, Numeric, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class EnglishTest(Base):
    __tablename__ = "english_tests"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    exam_type = Column(String)
    status = Column(String)
    overall_score = Column(Numeric)
    reading_score = Column(Numeric)
    writing_score = Column(Numeric)
    listening_score = Column(Numeric)
    speaking_score = Column(Numeric)
    exam_date = Column(Date)

    student = relationship("Student", backref="english_tests") 