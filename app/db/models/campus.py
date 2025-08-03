from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Campus(Base):
    __tablename__ = "campuses"
    id = Column(Integer, primary_key=True, index=True)
    university_id = Column(Integer, ForeignKey("universities.id", ondelete="CASCADE"))
    campus_name = Column(String)
    location = Column(String)
    state = Column(String)
    country = Column(String)

    university = relationship("University", back_populates="campuses")
    deposits = relationship("Deposit", back_populates="campus")
    payment_plans = relationship("PaymentPlan", back_populates="campus")
    programs = relationship("Program", back_populates="campus") 