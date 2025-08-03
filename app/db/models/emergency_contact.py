from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship as sa_relationship
from app.db.base import Base

class EmergencyContact(Base):
    __tablename__ = "emergency_contacts"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    relationship = Column("relationship", String)

    student = sa_relationship("Student", backref="emergency_contacts") 