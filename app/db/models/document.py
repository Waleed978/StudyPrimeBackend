from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base

class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    file_name = Column(String, nullable=False)
    document_type = Column(String)
    file_path = Column(String, nullable=False)
    uploaded_at = Column(DateTime)

    student = relationship("Student", backref="documents") 