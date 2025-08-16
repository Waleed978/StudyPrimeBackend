import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.session import SessionLocal
from app.db.models.course import Course
from app.db.models.intake import Intake
from app.db.models.program import Program
from app.db.models.university import University
from app.db.models.campus import Campus

def check_data():
    db = SessionLocal()
    try:
        print("=== Checking Database Data ===")
        
        # Check courses
        courses = db.query(Course).all()
        print(f"Total courses: {len(courses)}")
        for course in courses:
            print(f"Course ID: {course.id}, Name: {course.course_name}, Program ID: {course.program_id}")
        
        # Check intakes
        intakes = db.query(Intake).all()
        print(f"\nTotal intakes: {len(intakes)}")
        for intake in intakes:
            print(f"Intake ID: {intake.id}, Intake: {intake.intake}, Year: {intake.year}, Course ID: {intake.course_id}")
        
        # Check programs
        programs = db.query(Program).all()
        print(f"\nTotal programs: {len(programs)}")
        for program in programs:
            print(f"Program ID: {program.id}, Level: {program.level}, Type: {program.type}, Campus ID: {program.campus_id}")
        
        # Check universities
        universities = db.query(University).all()
        print(f"\nTotal universities: {len(universities)}")
        for uni in universities:
            print(f"University ID: {uni.id}, Name: {uni.university_name}")
        
        # Check campuses
        campuses = db.query(Campus).all()
        print(f"\nTotal campuses: {len(campuses)}")
        for campus in campuses:
            print(f"Campus ID: {campus.id}, Location: {campus.location}, University ID: {campus.university_id}")
        
        # Check if course_id=1 and intake_id=1 exists
        course_1 = db.query(Course).filter(Course.id == 1).first()
        intake_1 = db.query(Intake).filter(Intake.id == 1).first()
        
        print(f"\n=== Specific Check ===")
        print(f"Course ID 1 exists: {course_1 is not None}")
        if course_1:
            print(f"Course 1 details: {course_1.course_name}, Program ID: {course_1.program_id}")
        
        print(f"Intake ID 1 exists: {intake_1 is not None}")
        if intake_1:
            print(f"Intake 1 details: {intake_1.intake}, Year: {intake_1.year}, Course ID: {intake_1.course_id}")
        
        # Check if they match
        if course_1 and intake_1:
            print(f"Intake 1 belongs to Course 1: {intake_1.course_id == 1}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    check_data() 