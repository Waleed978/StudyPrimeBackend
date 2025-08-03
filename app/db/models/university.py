from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.base import Base

class University(Base):
    __tablename__ = "universities"
    id = Column(Integer, primary_key=True, index=True)
    university_name = Column(String)
    no_of_campuses = Column(Integer)
    ranking_uk = Column(Integer)
    ranking_global = Column(Integer)

    campuses = relationship("Campus", back_populates="university") 