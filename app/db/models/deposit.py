from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Deposit(Base):
    __tablename__ = "deposits"
    id = Column(Integer, primary_key=True, index=True)
    campus_id = Column(Integer, ForeignKey("campuses.id", ondelete="CASCADE"))
    stage = Column(String)
    fixed_or_variable = Column(String)
    figure = Column(Integer)

    campus = relationship("Campus", back_populates="deposits") 