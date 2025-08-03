from sqlalchemy import Column, Integer, String, Date, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from app.db.base import Base

class LeadDetail(Base):
    __tablename__ = "lead_details"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    lead_quality = Column(String)
    follow_up_date = Column(Date)
    counsellor_name = Column(String)
    sub_agent = Column(String)
    lead_source = Column(String)
    lead_stage = Column(String)
    date_created = Column(TIMESTAMP)
    created_by = Column(Integer, ForeignKey("consultants.id", ondelete="SET NULL"))

    student = relationship("Student", backref="lead_details")
    consultant = relationship("Consultant", backref="created_leads", foreign_keys=[created_by]) 