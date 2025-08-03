from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class PassportDetail(Base):
    __tablename__ = "passport_details"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    passport_number = Column(String)
    issue_country = Column(String)
    issue_state = Column(String)
    issue_date = Column(Date)
    expiry_date = Column(Date)

    student = relationship("Student", backref="passport_details") 