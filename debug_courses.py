import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.session import SessionLocal
from app.db.models.course import Course
from app.db.models.intake import Intake

def debug_courses():
    db = SessionLocal()
    try:
        print("=== Debugging Course-Intake Combinations ===")
        
        # Check all courses
        courses = db.query(Course).all()
        print(f"Total courses: {len(courses)}")
        for course in courses:
            print(f"Course ID: {course.id}, Name: {course.course_name}")
        
        # Check all intakes
        intakes = db.query(Intake).all()
        print(f"\nTotal intakes: {len(intakes)}")
        for intake in intakes:
            print(f"Intake ID: {intake.id}, Intake: {intake.intake}, Year: {intake.year}, Course ID: {intake.course_id}")
        
        # Check specific combinations you're testing
        test_combinations = [
            (1, 1),
            (2, 1), 
            (2, 3)
        ]
        
        print(f"\n=== Testing Your Combinations ===")
        for course_id, intake_id in test_combinations:
            course = db.query(Course).filter(Course.id == course_id).first()
            intake = db.query(Intake).filter(Intake.id == intake_id).first()
            
            print(f"\nTesting: Course ID {course_id}, Intake ID {intake_id}")
            print(f"Course exists: {course is not None}")
            if course:
                print(f"  Course name: {course.course_name}")
            
            print(f"Intake exists: {intake is not None}")
            if intake:
                print(f"  Intake: {intake.intake}, Year: {intake.year}, Course ID: {intake.course_id}")
            
            # Check if they match
            if course and intake:
                print(f"  Intake belongs to Course: {intake.course_id == course_id}")
                if intake.course_id != course_id:
                    print(f"  ❌ MISMATCH: Intake {intake_id} belongs to Course {intake.course_id}, not Course {course_id}")
            else:
                print(f"  ❌ MISSING: Either course or intake doesn't exist")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    debug_courses() 