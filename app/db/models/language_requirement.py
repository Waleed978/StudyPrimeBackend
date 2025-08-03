from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class LanguageRequirement(Base):
    __tablename__ = "language_requirements"
    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"))
    test_id = Column(Integer, ForeignKey("language_tests.id", ondelete="CASCADE"))
    test_score_overall = Column(String)
    listening = Column(Numeric)
    reading = Column(Numeric)
    writing = Column(Numeric)
    speaking = Column(Numeric)

    course = relationship("Course", back_populates="language_requirements")
    language_test = relationship("LanguageTest", back_populates="language_requirements") 