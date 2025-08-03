from sqlalchemy import Column, Integer, String, Boolean, Date, Numeric
from app.db.base import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    given_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    mobile_number = Column(String, nullable=False)
    email = Column(String, nullable=False)
    gender = Column(String)
    date_of_birth = Column(Date)
    marital_status = Column(String)
    nationality = Column(String)
    place_of_birth = Column(String)
    highest_qualification = Column(String)
    study_gap_years = Column(Numeric)
    total_years_of_education = Column(Numeric)
    has_work_experience = Column(Boolean)
    personal_notes = Column(String) 