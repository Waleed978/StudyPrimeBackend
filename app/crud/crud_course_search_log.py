from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func, distinct
from app.db.models.course_search_log import CourseSearchLog
from app.db.models.campus import Campus
from app.db.models.program import Program
from app.db.models.course import Course
from app.db.models.intake import Intake
from app.db.models.university import University
from app.db.models.student_consultant import StudentConsultant
from app.schemas.course_search_log import CourseSearchLogCreate
from typing import List, Optional, Dict, Any

def get(db: Session, log_id: int) -> Optional[CourseSearchLog]:
    return db.query(CourseSearchLog).filter(CourseSearchLog.id == log_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[CourseSearchLog]:
    return db.query(CourseSearchLog).offset(skip).limit(limit).all()

def get_by_student_id(db: Session, student_id: int, skip: int = 0, limit: int = 100) -> List[CourseSearchLog]:
    return db.query(CourseSearchLog).filter(CourseSearchLog.student_id == student_id).offset(skip).limit(limit).all()

def check_existing_combination(db: Session, student_id: int, course_id: int, intake_id: int) -> Optional[CourseSearchLog]:
    """Check if a student has already added this course-intake combination"""
    return db.query(CourseSearchLog).filter(
        CourseSearchLog.student_id == student_id,
        CourseSearchLog.course_id == course_id,
        CourseSearchLog.intake_id == intake_id
    ).first()

def create(db: Session, log_in: CourseSearchLogCreate) -> Dict[str, Any]:
    # Check if the combination already exists
    existing_log = check_existing_combination(db, log_in.student_id, log_in.course_id, log_in.intake_id)
    
    if existing_log:
        return {
            "success": False,
            "message": "This course is already added for this intake against this student",
            "existing_log": existing_log,
            "log": None,
            "error": None
        }
    
    try:
        db_obj = CourseSearchLog(**log_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return {
            "success": True,
            "message": "Course search log created successfully",
            "log": db_obj,
            "existing_log": None,
            "error": None
        }
    except IntegrityError as e:
        db.rollback()
        # Handle any other integrity errors
        return {
            "success": False,
            "message": "Database integrity error occurred",
            "log": None,
            "existing_log": None,
            "error": str(e)
        }

def update(db: Session, log_id: int, log_in: dict) -> Optional[CourseSearchLog]:
    obj = get(db, log_id)
    if not obj:
        return None
    for field, value in log_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, log_id: int) -> bool:
    obj = get(db, log_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True

def get_country_wise_statistics(db: Session) -> List[Dict[str, Any]]:
    """
    Get country-wise statistics showing total and successful student counts.
    
    Returns:
        List of dictionaries with country, total, and successful counts
    """
    # Query to get total counts per country
    total_query = db.query(
        Campus.country,
        func.count(distinct(CourseSearchLog.student_id)).label('total')
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).group_by(
        Campus.country
    )
    
    # Query to get successful counts per country
    successful_query = db.query(
        Campus.country,
        func.count(distinct(CourseSearchLog.student_id)).label('successful')
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).filter(
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        Campus.country
    )
    
    # Execute queries
    total_results = total_query.all()
    successful_results = successful_query.all()
    
    # Create dictionaries for easy lookup
    total_dict = {result.country: result.total for result in total_results}
    successful_dict = {result.country: result.successful for result in successful_results}
    
    # Combine results
    all_countries = set(total_dict.keys()) | set(successful_dict.keys())
    country_stats = []
    
    for country in all_countries:
        country_stats.append({
            "country": country,
            "total": total_dict.get(country, 0),
            "successful": successful_dict.get(country, 0)
        })
    
    # Sort by total count (descending)
    country_stats.sort(key=lambda x: x['total'], reverse=True)
    
    return country_stats

def get_session_by_session_statistics(db: Session) -> List[Dict[str, Any]]:
    """
    Get session-by-session enrollment statistics for each country.
    
    Returns:
        List of dictionaries with country and their session statistics
    """
    # First, get all distinct sessions (intake + year) for each country
    distinct_sessions_query = db.query(
        Campus.country,
        Intake.intake,
        Intake.year
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        Intake, CourseSearchLog.intake_id == Intake.id
    ).distinct().order_by(
        Campus.country, Intake.year, Intake.intake
    )
    
    distinct_sessions = distinct_sessions_query.all()
    
    # Get successful enrollment counts for each session
    enrollment_counts_query = db.query(
        Campus.country,
        Intake.intake,
        Intake.year,
        func.count(distinct(CourseSearchLog.student_id)).label('enrollment_count')
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        Intake, CourseSearchLog.intake_id == Intake.id
    ).filter(
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        Campus.country, Intake.intake, Intake.year
    )
    
    enrollment_counts = enrollment_counts_query.all()
    
    # Create a dictionary for quick lookup of enrollment counts
    enrollment_dict = {}
    for result in enrollment_counts:
        key = (result.country, result.intake, result.year)
        enrollment_dict[key] = result.enrollment_count
    
    # Group sessions by country
    country_sessions = {}
    for session in distinct_sessions:
        country = session.country
        if country not in country_sessions:
            country_sessions[country] = []
        
        # Get enrollment count (0 if no successful enrollments)
        key = (session.country, session.intake, session.year)
        enrollment_count = enrollment_dict.get(key, 0)
        
        country_sessions[country].append({
            "intake": session.intake,
            "year": session.year,
            "enrollment_count": enrollment_count
        })
    
    # Convert to final format and sort
    session_statistics = []
    for country, sessions in country_sessions.items():
        # Sort sessions by year, then by intake month
        month_order = {
            'January': 1, 'February': 2, 'March': 3, 'April': 4,
            'May': 5, 'June': 6, 'July': 7, 'August': 8,
            'September': 9, 'October': 10, 'November': 11, 'December': 12
        }
        
        sessions.sort(key=lambda x: (x['year'], month_order.get(x['intake'], 13)))
        
        session_statistics.append({
            "country": country,
            "sessions": sessions
        })
    
    # Sort countries alphabetically
    session_statistics.sort(key=lambda x: x['country'])
    
    return session_statistics

def get_university_wise_statistics(db: Session) -> List[Dict[str, Any]]:
    """
    Get university-wise statistics showing total and successful student counts.
    
    This aggregates all campuses of a university together, regardless of their countries.
    
    Returns:
        List of dictionaries with university, total, and successful counts
    """
    # Query to get total counts per university
    total_query = db.query(
        University.university_name,
        func.count(distinct(CourseSearchLog.student_id)).label('total')
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        University, Campus.university_id == University.id
    ).group_by(
        University.university_name
    )
    
    # Query to get successful counts per university
    successful_query = db.query(
        University.university_name,
        func.count(distinct(CourseSearchLog.student_id)).label('successful')
    ).select_from(
        CourseSearchLog
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        University, Campus.university_id == University.id
    ).filter(
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        University.university_name
    )
    
    # Execute queries
    total_results = total_query.all()
    successful_results = successful_query.all()
    
    # Create dictionaries for easy lookup
    total_dict = {result.university_name: result.total for result in total_results}
    successful_dict = {result.university_name: result.successful for result in successful_results}
    
    # Combine results
    all_universities = set(total_dict.keys()) | set(successful_dict.keys())
    university_stats = []
    
    for university in all_universities:
        university_stats.append({
            "university": university,
            "total": total_dict.get(university, 0),
            "successful": successful_dict.get(university, 0)
        })
    
    # Sort by total count (descending)
    university_stats.sort(key=lambda x: x['total'], reverse=True)
    
    return university_stats

def get_country_wise_statistics_by_consultant(db: Session, consultant_id: int) -> List[Dict[str, Any]]:
    """
    Get country-wise statistics for students assigned to a specific consultant.
    
    Returns:
        List of dictionaries with country, total, and successful counts for the consultant's students
    """
    # Query to get total counts per country for specific consultant
    total_query = db.query(
        Campus.country,
        func.count(distinct(CourseSearchLog.student_id)).label('total')
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id
    ).group_by(
        Campus.country
    )
    
    # Query to get successful counts per country for specific consultant
    successful_query = db.query(
        Campus.country,
        func.count(distinct(CourseSearchLog.student_id)).label('successful')
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id,
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        Campus.country
    )
    
    # Execute queries
    total_results = total_query.all()
    successful_results = successful_query.all()
    
    # Create dictionaries for easy lookup
    total_dict = {result.country: result.total for result in total_results}
    successful_dict = {result.country: result.successful for result in successful_results}
    
    # Combine results
    all_countries = set(total_dict.keys()) | set(successful_dict.keys())
    country_stats = []
    
    for country in all_countries:
        country_stats.append({
            "country": country,
            "total": total_dict.get(country, 0),
            "successful": successful_dict.get(country, 0)
        })
    
    # Sort by total count (descending)
    country_stats.sort(key=lambda x: x['total'], reverse=True)
    
    return country_stats

def get_session_by_session_statistics_by_consultant(db: Session, consultant_id: int) -> List[Dict[str, Any]]:
    """
    Get session-by-session enrollment statistics for students assigned to a specific consultant.
    
    Returns:
        List of dictionaries with country and their session statistics for the consultant's students
    """
    # First, get all distinct sessions (intake + year) for each country for specific consultant
    distinct_sessions_query = db.query(
        Campus.country,
        Intake.intake,
        Intake.year
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        Intake, CourseSearchLog.intake_id == Intake.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id
    ).distinct().order_by(
        Campus.country, Intake.year, Intake.intake
    )
    
    distinct_sessions = distinct_sessions_query.all()
    
    # Get successful enrollment counts for each session for specific consultant
    enrollment_counts_query = db.query(
        Campus.country,
        Intake.intake,
        Intake.year,
        func.count(distinct(CourseSearchLog.student_id)).label('enrollment_count')
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        Intake, CourseSearchLog.intake_id == Intake.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id,
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        Campus.country, Intake.intake, Intake.year
    )
    
    enrollment_counts = enrollment_counts_query.all()
    
    # Create a dictionary for quick lookup of enrollment counts
    enrollment_dict = {}
    for result in enrollment_counts:
        key = (result.country, result.intake, result.year)
        enrollment_dict[key] = result.enrollment_count
    
    # Group sessions by country
    country_sessions = {}
    for session in distinct_sessions:
        country = session.country
        if country not in country_sessions:
            country_sessions[country] = []
        
        # Get enrollment count (0 if no successful enrollments)
        key = (session.country, session.intake, session.year)
        enrollment_count = enrollment_dict.get(key, 0)
        
        country_sessions[country].append({
            "intake": session.intake,
            "year": session.year,
            "enrollment_count": enrollment_count
        })
    
    # Convert to final format and sort
    session_statistics = []
    for country, sessions in country_sessions.items():
        # Sort sessions by year, then by intake month
        month_order = {
            'January': 1, 'February': 2, 'March': 3, 'April': 4,
            'May': 5, 'June': 6, 'July': 7, 'August': 8,
            'September': 9, 'October': 10, 'November': 11, 'December': 12
        }
        
        sessions.sort(key=lambda x: (x['year'], month_order.get(x['intake'], 13)))
        
        session_statistics.append({
            "country": country,
            "sessions": sessions
        })
    
    # Sort countries alphabetically
    session_statistics.sort(key=lambda x: x['country'])
    
    return session_statistics

def get_university_wise_statistics_by_consultant(db: Session, consultant_id: int) -> List[Dict[str, Any]]:
    """
    Get university-wise statistics for students assigned to a specific consultant.
    
    Returns:
        List of dictionaries with university, total, and successful counts for the consultant's students
    """
    # Query to get total counts per university for specific consultant
    total_query = db.query(
        University.university_name,
        func.count(distinct(CourseSearchLog.student_id)).label('total')
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        University, Campus.university_id == University.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id
    ).group_by(
        University.university_name
    )
    
    # Query to get successful counts per university for specific consultant
    successful_query = db.query(
        University.university_name,
        func.count(distinct(CourseSearchLog.student_id)).label('successful')
    ).select_from(
        CourseSearchLog
    ).join(
        StudentConsultant, CourseSearchLog.student_id == StudentConsultant.student_id
    ).join(
        Course, CourseSearchLog.course_id == Course.id
    ).join(
        Program, Course.program_id == Program.id
    ).join(
        Campus, Program.campus_id == Campus.id
    ).join(
        University, Campus.university_id == University.id
    ).filter(
        StudentConsultant.consultant_user_id == consultant_id,
        CourseSearchLog.course_status == 'successful'
    ).group_by(
        University.university_name
    )
    
    # Execute queries
    total_results = total_query.all()
    successful_results = successful_query.all()
    
    # Create dictionaries for easy lookup
    total_dict = {result.university_name: result.total for result in total_results}
    successful_dict = {result.university_name: result.successful for result in successful_results}
    
    # Combine results
    all_universities = set(total_dict.keys()) | set(successful_dict.keys())
    university_stats = []
    
    for university in all_universities:
        university_stats.append({
            "university": university,
            "total": total_dict.get(university, 0),
            "successful": successful_dict.get(university, 0)
        })
    
    # Sort by total count (descending)
    university_stats.sort(key=lambda x: x['total'], reverse=True)
    
    return university_stats 