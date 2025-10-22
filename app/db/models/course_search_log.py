from sqlalchemy import Column, Integer, String, ForeignKey, TIMESTAMP, Text, UniqueConstraint, CheckConstraint
from sqlalchemy.orm import relationship
from app.db.base import Base

class CourseSearchLog(Base):
    __tablename__ = "course_search_log"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    intake_id = Column(Integer, ForeignKey("intakes.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    shortlist_date = Column(TIMESTAMP)
    notes = Column(Text)
    course_status = Column(String, default='unsuccessful', nullable=False)

    # Add unique constraint for student_id, course_id, and intake_id combination
    # Add check constraint for course_status
    __table_args__ = (
        UniqueConstraint('student_id', 'course_id', 'intake_id', name='uq_student_course_intake'),
        CheckConstraint("course_status IN ('successful', 'unsuccessful')", name='ck_course_status'),
    )

    student = relationship("Student", backref="course_search_logs")
    course = relationship("Course")
    intake = relationship("Intake")
    user = relationship("User") 