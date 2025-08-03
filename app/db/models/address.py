from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Address(Base):
    __tablename__ = "addresses"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    address_type = Column(String)
    line1 = Column(String)
    line2 = Column(String)
    street = Column(String)
    country = Column(String)
    state = Column(String)
    city = Column(String)
    pincode = Column(String)

    student = relationship("Student", backref="addresses") 