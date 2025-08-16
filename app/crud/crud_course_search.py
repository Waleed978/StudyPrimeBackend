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
from app.db.models.scholarship import Scholarship
from app.db.models.qualification_requirement import QualificationRequirement
from app.schemas.course_search import CourseSearchFilters, CourseSearchResult, AcceptedTest, TestScore, LanguageWaiverInfo, PaymentPlanInfo, ScholarshipInfo, QualificationRequirementInfo
from typing import List, Dict, Any

def search_courses(db: Session, filters: CourseSearchFilters) -> Dict[str, Any]:
    """
    Search courses with dynamic filtering based on the complex SQL query
    """
    # Create a subquery to get the first deposit for each campus
    first_deposit_subquery = db.query(
        Deposit.campus_id,
        func.min(Deposit.id).label('first_deposit_id')
    ).group_by(Deposit.campus_id).subquery()
    
    # Build the base query with all necessary joins
    query = db.query(
        Course.id.label('course_id'),  # Added for student course selection
        Intake.id.label('intake_id'),  # Added for student course selection
        University.university_name,
        Course.course_name,
        Program.level.label('program_level'),
        Program.type.label('program_type'),
        Campus.id.label('campus_id'),  # <-- Add this line
        Campus.location,
        Campus.state,
        Campus.country,
        Intake.intake,
        Intake.year,
        Intake.fee_year.label('first_year_tuition_fee'),
        Deposit.figure.label('deposit_amount'),
        Deposit.fixed_or_variable.label('deposit_type'),
        func.max(AssessmentMode.mode_name).label('assessment_mode'),  # Use max to get one value
        # payment_plan_type removed
        case(
            (LanguageWaiver.course_id.isnot(None), True),
            else_=False
        ).label('has_language_waiver')
        # Removed accepted_tests string_agg
    ).select_from(University)\
     .join(Campus, Campus.university_id == University.id)\
     .join(Program, Program.campus_id == Campus.id)\
     .join(Course, Course.program_id == Program.id)\
     .join(Intake, Intake.course_id == Course.id)\
     .outerjoin(first_deposit_subquery, first_deposit_subquery.c.campus_id == Campus.id)\
     .outerjoin(Deposit, and_(Deposit.campus_id == Campus.id, Deposit.id == first_deposit_subquery.c.first_deposit_id))\
     .outerjoin(AssessmentMode, AssessmentMode.course_id == Course.id)\
     .outerjoin(PaymentPlan, PaymentPlan.campus_id == Campus.id)\
     .outerjoin(LanguageWaiver, LanguageWaiver.course_id == Course.id)\
     .outerjoin(LanguageRequirement, LanguageRequirement.course_id == Course.id)\
     .outerjoin(LanguageTest, LanguageTest.id == LanguageRequirement.test_id)
    
    # Apply filters
    conditions = []
    
    # Course name filter (multiple values)
    if filters.course_name:
        conditions.append(Course.course_name.in_(filters.course_name))
    
    # University name filter (multiple values)
    if filters.university_name:
        conditions.append(University.university_name.in_(filters.university_name))
    
    # Country filter (multiple values)
    if filters.country:
        conditions.append(Campus.country.in_(filters.country))
    
    # State filter (multiple values)
    if filters.state:
        conditions.append(Campus.state.in_(filters.state))
    
    # Location filter (multiple values)
    if filters.location:
        conditions.append(Campus.location.in_(filters.location))
    
    # Program level filter (multiple values)
    if filters.program_level:
        conditions.append(Program.level.in_(filters.program_level))
    
    # Program type filter (multiple values)
    if filters.program_type:
        conditions.append(Program.type.in_(filters.program_type))
    
    # Handle intake filters (multiple values)
    if filters.intake:
        conditions.append(Intake.intake.in_(filters.intake))
    
    if filters.intake_year:
        conditions.append(Intake.year.in_(filters.intake_year))
    
    if filters.max_fee_year:
        conditions.append(Intake.fee_year <= filters.max_fee_year)
    
    if filters.max_deposit:
        conditions.append(Deposit.figure <= filters.max_deposit)
    
    # Assessment mode filter (multiple values)
    if filters.assessment_mode:
        conditions.append(AssessmentMode.mode_name.in_(filters.assessment_mode))
    
    # Payment plan type filter (multiple values)
    if filters.payment_plan_type:
        conditions.append(PaymentPlan.plan_type.in_(filters.payment_plan_type))
    
    # Language waiver filter
    if filters.has_language_waiver is not None:
        if filters.has_language_waiver:
            # Courses that have language waiver (course_id exists in language_waivers table)
            conditions.append(LanguageWaiver.course_id.isnot(None))
        else:
            # Courses that don't have language waiver (course_id doesn't exist in language_waivers table)
            # Use a subquery to check if course_id exists in language_waivers table
            subquery = db.query(LanguageWaiver.course_id).distinct().subquery()
            conditions.append(~Course.id.in_(db.query(subquery.c.course_id)))
    
    # Language test filter (multiple values)
    if filters.test_names:
        conditions.append(LanguageTest.test_name.in_(filters.test_names))
    
    # Apply all conditions
    if conditions:
        query = query.filter(and_(*conditions))
    
    # Group by clause - only group by the essential fields to avoid duplicates
    query = query.group_by(
        Course.id,  # Added for student course selection
        Intake.id,  # Added for student course selection
        University.university_name, 
        Course.course_name, 
        Program.level, 
        Program.type,
        Campus.id,  # <-- Add this line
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
    
    # Get total count before pagination
    total_count = query.count()
    
    # Apply pagination
    query = query.offset(filters.skip).limit(filters.limit)
    
    # Execute query
    results = query.all()
    
    # Format results
    # For each course, build accepted_tests as a list of objects
    course_results = []
    for result in results:
        # Query all language requirements for this course
        lang_reqs = db.query(LanguageRequirement, LanguageTest).\
            join(LanguageTest, LanguageTest.id == LanguageRequirement.test_id).\
            filter(LanguageRequirement.course_id == result.course_id).all()
        # Group by test_name, type, and mode combination
        test_map = {}
        for lang_req, lang_test in lang_reqs:
            test_key = (lang_test.test_name, lang_test.type, lang_test.mode)
            score_obj = TestScore(
                overall=safe_float(lang_req.test_score_overall),
                listening=float(lang_req.listening) if lang_req.listening is not None else None,
                reading=float(lang_req.reading) if lang_req.reading is not None else None,
                writing=float(lang_req.writing) if lang_req.writing is not None else None,
                speaking=float(lang_req.speaking) if lang_req.speaking is not None else None,
            )
            if test_key not in test_map:
                test_map[test_key] = {
                    'test_name': lang_test.test_name,
                    'type': lang_test.type,
                    'mode': lang_test.mode,
                    'scores': []
                }
            test_map[test_key]['scores'].append(score_obj)
        accepted_tests = [
            AcceptedTest(
                test_name=test_data['test_name'], 
                type=test_data['type'],
                mode=test_data['mode'],
                scores=test_data['scores']
            ) for test_data in test_map.values()
        ]

        # Fetch the first language waiver for this course
        waiver = db.query(LanguageWaiver).filter(LanguageWaiver.course_id == result.course_id).first()
        if waiver:
            waiver_info = LanguageWaiverInfo(
                study_gap=float(waiver.study_gap) if waiver.study_gap is not None else None,
                last_qualification_type=waiver.last_qualification_type,
                cgpa=float(waiver.cgpa) if waiver.cgpa is not None else None,
                hsc_total_marks=float(waiver.hsc_total_marks) if waiver.hsc_total_marks is not None else None,
                hsc_english_marks=float(waiver.hsc_english_marks) if waiver.hsc_english_marks is not None else None,
                special_conditions=waiver.special_conditions
            )
        else:
            waiver_info = None

        # Fetch all payment plans for the campus of this course
        payment_plans_query = db.query(PaymentPlan).filter(PaymentPlan.campus_id == result.campus_id).all()
        payment_plans = [
            PaymentPlanInfo(
                plan_type=plan.plan_type,
                deadline=plan.deadline,
                installment=plan.installment,
                due_at=plan.due_at,
                frequency=plan.frequency,
                type=plan.type,
                detail=plan.detail
            ) for plan in payment_plans_query
        ]

        # Fetch all scholarships for this course
        scholarships_query = db.query(Scholarship).filter(Scholarship.course_id == result.course_id).all()
        scholarships = [
            ScholarshipInfo(
                criteria=scholarship.criteria,
                discount_fixed=float(scholarship.discount_fixed) if scholarship.discount_fixed is not None else None,
                discount_percent=float(scholarship.discount_percent) if scholarship.discount_percent is not None else None,
                submission_type=scholarship.submission_type,
                discount_duration_type=scholarship.discount_duration_type
            ) for scholarship in scholarships_query
        ]

        # Fetch all qualification requirements for this course
        qualification_requirements_query = db.query(QualificationRequirement).filter(QualificationRequirement.course_id == result.course_id).all()
        qualification_requirements = [
            QualificationRequirementInfo(
                criteria=req.criteria
            ) for req in qualification_requirements_query
        ]

        course_data = CourseSearchResult(
            course_id=result.course_id,  # Added for student course selection
            intake_id=result.intake_id,  # Added for student course selection
            university_name=result.university_name,
            course_name=result.course_name,
            program_level=result.program_level,
            program_type=result.program_type,
            location=result.location,
            state=result.state,
            country=result.country,
            intake=result.intake,
            year=result.year,
            first_year_tuition_fee=result.first_year_tuition_fee,
            deposit_amount=result.deposit_amount,
            deposit_type=result.deposit_type,
            assessment_mode=result.assessment_mode,
            payment_plans=payment_plans,
            has_language_waiver=waiver_info,
            accepted_tests=accepted_tests,
            scholarships=scholarships,
            qualification_requirements=qualification_requirements
        )
        course_results.append(course_data)
    return {
        "courses": course_results,
        "total_count": total_count,
        "filters_applied": filters.dict(exclude_none=True)
    }

def safe_float(val):
    try:
        return float(val)
    except (TypeError, ValueError):
        return None 