from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func, text, distinct, case
from app.db.models.course import Course
from app.db.models.program import Program
from app.db.models.university import University
from app.db.models.campus import Campus
from app.db.models.intake import Intake
from app.db.models.deposit import Deposit
from app.db.models.assessment_mode import AssessmentMode
from app.db.models.payment_plan import PaymentPlan
from app.db.models.language_waiver import LanguageWaiver
from app.db.models.language_requirement import LanguageRequirement
from app.db.models.language_test import LanguageTest
from app.schemas.course_details import CourseDetailsResponse, CourseIntakeCombination
from typing import List, Dict, Any

def get_course_details(db: Session, course_intake_combinations: List[CourseIntakeCombination]) -> List[CourseDetailsResponse]:
    """
    Get detailed course information for multiple course-intake combinations
    """
    if not course_intake_combinations:
        return []
    
    # Build conditions for the specific course-intake combinations
    conditions = []
    for combo in course_intake_combinations:
        conditions.append(
            and_(
                Course.id == combo.course_id,
                Intake.id == combo.intake_id
            )
        )
    
    # Create a subquery to get the first deposit for each campus
    first_deposit_subquery = db.query(
        Deposit.campus_id,
        func.min(Deposit.id).label('first_deposit_id')
    ).group_by(Deposit.campus_id).subquery()
    
    # Build the base query with all necessary joins
    query = db.query(
        Course.id.label('course_id'),
        Intake.id.label('intake_id'),
        University.university_name,
        Course.course_name,
        Program.level.label('program_level'),
        Program.type.label('program_type'),
        Campus.location,
        Campus.state,
        Campus.country,
        Intake.intake,
        Intake.year,
        Intake.fee_year.label('first_year_tuition_fee'),
        Deposit.figure.label('deposit_amount'),
        Deposit.fixed_or_variable.label('deposit_type'),
        func.max(AssessmentMode.mode_name).label('assessment_mode'),
        func.max(PaymentPlan.plan_type).label('payment_plan_type'),
        case(
            (LanguageWaiver.course_id.isnot(None), True),
            else_=False
        ).label('has_language_waiver'),
        func.string_agg(func.distinct(LanguageTest.test_name), ', ').label('accepted_tests')
    ).select_from(University)\
     .join(Campus, Campus.university_id == University.id)\
     .join(Program, Program.campus_id == Campus.id)\
     .join(Course, Course.program_id == Program.id)\
     .join(Intake, Intake.course_id == Course.id)\
     .join(first_deposit_subquery, first_deposit_subquery.c.campus_id == Campus.id)\
     .join(Deposit, and_(Deposit.campus_id == Campus.id, Deposit.id == first_deposit_subquery.c.first_deposit_id))\
     .outerjoin(AssessmentMode, AssessmentMode.course_id == Course.id)\
     .outerjoin(PaymentPlan, PaymentPlan.campus_id == Campus.id)\
     .outerjoin(LanguageWaiver, LanguageWaiver.course_id == Course.id)\
     .outerjoin(LanguageRequirement, LanguageRequirement.course_id == Course.id)\
     .outerjoin(LanguageTest, LanguageTest.id == LanguageRequirement.test_id)
    
    # Apply the course-intake combination filters
    if conditions:
        query = query.filter(or_(*conditions))
    
    # Group by clause to avoid duplicates
    query = query.group_by(
        Course.id,
        Intake.id,
        University.university_name,
        Course.course_name,
        Program.level,
        Program.type,
        Campus.location,
        Campus.state,
        Campus.country,
        Intake.intake,
        Intake.year,
        Intake.fee_year,
        Deposit.figure,
        Deposit.fixed_or_variable,
        LanguageWaiver.course_id
    )
    
    # Execute query
    results = query.all()
    
    # Format results
    course_details = []
    for result in results:
        # Generate tags based on criteria (you can customize these)
        tags = []
        if result.first_year_tuition_fee and result.first_year_tuition_fee < 20000:
            tags.append("Affordable Option")
        if result.deposit_amount and result.deposit_amount < 100:
            tags.append("Quick Admit Response")
        if result.has_language_waiver:
            tags.append("High Admit Rate")
        
        course_data = CourseDetailsResponse(
            course_id=result.course_id,
            intake_id=result.intake_id,
            university_name=result.university_name,
            course_name=result.course_name,
            location=result.location,
            state=result.state,
            country=result.country,
            program_level=result.program_level,
            program_type=result.program_type,
            intake=result.intake,
            year=result.year,
            first_year_tuition_fee=result.first_year_tuition_fee,
            deposit_amount=result.deposit_amount,
            deposit_type=result.deposit_type,
            assessment_mode=result.assessment_mode,
            payment_plan_type=result.payment_plan_type,
            has_language_waiver=result.has_language_waiver,
            accepted_tests=result.accepted_tests,
            is_verified=True,
            tags=tags
        )
        course_details.append(course_data)
    
    return course_details 