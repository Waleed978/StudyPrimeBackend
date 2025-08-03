from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.schemas.course_search import CourseSearchFilters, CourseSearchResponse
from app.crud import crud_course_search
from app.db.session import SessionLocal
from typing import Optional, List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def parse_intake_and_year(intake_values: Optional[List[str]]) -> tuple[Optional[List[str]], Optional[List[int]]]:
    """
    Parse combined intake+year values and separate them
    Example: "May 2025" -> intake="May", year=2025
    """
    if not intake_values:
        return None, None
    
    intakes = []
    years = []
    
    for value in intake_values:
        # Check if it contains a year (4 digits)
        import re
        year_match = re.search(r'\b(20\d{2})\b', value)
        
        if year_match:
            # Extract year and intake
            year = int(year_match.group(1))
            intake = value.replace(year_match.group(1), '').strip()
            
            if intake:
                intakes.append(intake)
                years.append(year)
        else:
            # No year found, treat as intake only
            intakes.append(value)
    
    return intakes if intakes else None, years if years else None

@router.get("/search", response_model=CourseSearchResponse)
def search_courses(
    course_name: Optional[List[str]] = Query(None, description="Course names (can specify multiple)"),
    university_name: Optional[List[str]] = Query(None, description="University names (can specify multiple)"),
    country: Optional[List[str]] = Query(None, description="Countries (can specify multiple)"),
    state: Optional[List[str]] = Query(None, description="States (can specify multiple)"),
    location: Optional[List[str]] = Query(None, description="Locations (can specify multiple)"),
    program_level: Optional[List[str]] = Query(None, description="Program levels (can specify multiple, e.g., Undergraduate, Postgraduate)"),
    program_type: Optional[List[str]] = Query(None, description="Program types (can specify multiple, e.g., Taught, Research)"),
    intake: Optional[List[str]] = Query(None, description="Intake periods (can specify multiple, e.g., 'May 2025', 'September')"),
    intake_year: Optional[List[int]] = Query(None, description="Intake years (can specify multiple)"),
    max_fee_year: Optional[int] = Query(None, description="Maximum fee year"),
    max_deposit: Optional[int] = Query(None, description="Maximum deposit amount"),
    assessment_mode: Optional[List[str]] = Query(None, description="Assessment modes (can specify multiple)"),
    payment_plan_type: Optional[List[str]] = Query(None, description="Payment plan types (can specify multiple)"),
    has_language_waiver: Optional[bool] = Query(None, description="Language waiver availability (true/false)"),
    test_names: Optional[List[str]] = Query(None, description="Accepted language test names (can specify multiple)"),
    skip: int = Query(0, description="Number of records to skip"),
    limit: int = Query(100, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """
    Search courses with comprehensive filtering options.
    
    This endpoint allows users to search for courses using various filters:
    - Course and university information (supports multiple values)
    - Location filters (country, state, location) - supports multiple values
    - Program filters (level, type) - supports multiple values
    - Intake and fee information (supports multiple values)
    - Financial filters (deposit amounts)
    - Assessment and payment plan options (supports multiple values)
    - Language filters (waiver availability, test requirements) - supports multiple values
    
    All filters are optional and can be combined for precise search results.
    Multiple values for the same parameter are supported using OR logic.
    
    Intake format examples:
    - "May 2025" -> intake="May", year=2025
    - "September" -> intake="September" (no specific year)
    - "Fall 2024" -> intake="Fall", year=2024
    """
    # Parse intake values to handle combined format
    parsed_intake, parsed_year = parse_intake_and_year(intake)
    
    # Use parsed values or original values
    final_intake = parsed_intake if parsed_intake else intake
    final_intake_year = parsed_year if parsed_year else intake_year
    
    filters = CourseSearchFilters(
        course_name=course_name,
        university_name=university_name,
        country=country,
        state=state,
        location=location,
        program_level=program_level,
        program_type=program_type,
        intake=final_intake,
        intake_year=final_intake_year,
        max_fee_year=max_fee_year,
        max_deposit=max_deposit,
        assessment_mode=assessment_mode,
        payment_plan_type=payment_plan_type,
        has_language_waiver=has_language_waiver,
        test_names=test_names,
        skip=skip,
        limit=limit
    )
    
    return crud_course_search.search_courses(db, filters) 