from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class LanguageTest(Base):
    __tablename__ = "language_tests"
    id = Column(Integer, primary_key=True, index=True)
    test_name = Column(String)
    type = Column(String)
    mode = Column(String)

    language_requirements = relationship("LanguageRequirement", back_populates="language_test") 