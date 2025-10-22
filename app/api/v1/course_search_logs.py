from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.course_search_log import (
    CourseSearchLogCreate, 
    CourseSearchLogRead, 
    CourseSearchLogResponse,
    CourseSearchLogUpdate,
    CourseSearchLogUpdateWithStatus,
    CountryStatisticsResponse,
    SessionStatisticsResponse,
    UniversityStatisticsResponse
)
from app.crud import crud_course_search_log
from app.db.session import SessionLocal
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=CourseSearchLogResponse)
def create_course_search_log(log_in: CourseSearchLogCreate, db: Session = Depends(get_db)):
    result = crud_course_search_log.create(db, log_in)
    
    if not result["success"]:
        raise HTTPException(
            status_code=409, 
            detail=result["message"]
        )
    
    return result

@router.get("/", response_model=List[CourseSearchLogRead])
def list_course_search_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_course_search_log.get_multi(db, skip=skip, limit=limit)

@router.get("/student/{student_id}", response_model=List[CourseSearchLogRead])
def get_course_search_logs_by_student(student_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logs = crud_course_search_log.get_by_student_id(db, student_id, skip=skip, limit=limit)
    if not logs:
        return []
    return logs

@router.get("/{log_id}", response_model=CourseSearchLogRead)
def get_course_search_log(log_id: int, db: Session = Depends(get_db)):
    log = crud_course_search_log.get(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return log

@router.put("/{log_id}", response_model=CourseSearchLogRead)
def update_course_search_log(log_id: int, log_in: CourseSearchLogUpdate, db: Session = Depends(get_db)):
    # Filter out None values to only update provided fields
    update_data = {k: v for k, v in log_in.dict().items() if v is not None}
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    
    log = crud_course_search_log.update(db, log_id, update_data)
    if not log:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return log

@router.patch("/{log_id}/status", response_model=CourseSearchLogRead)
def update_course_status(log_id: int, status_update: CourseSearchLogUpdateWithStatus, db: Session = Depends(get_db)):
    """Update only the course_status field"""
    log = crud_course_search_log.update(db, log_id, status_update.dict())
    if not log:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return log

@router.delete("/{log_id}", response_model=dict)
def delete_course_search_log(log_id: int, db: Session = Depends(get_db)):
    success = crud_course_search_log.delete(db, log_id)
    if not success:
        raise HTTPException(status_code=404, detail="Course search log not found")
    return {"ok": True}

@router.get("/statistics/country-wise", response_model=CountryStatisticsResponse)
def get_country_wise_statistics(db: Session = Depends(get_db)):
    """
    Get country-wise statistics showing total and successful student counts.
    
    This endpoint joins course_search_log -> course -> program -> campus
    to get statistics grouped by country.
    
    Returns:
        CountryStatisticsResponse with country-wise statistics
    """
    try:
        country_stats = crud_course_search_log.get_country_wise_statistics(db)
        return CountryStatisticsResponse(country_stats=country_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving country statistics: {str(e)}"
        )

@router.get("/statistics/session-wise", response_model=SessionStatisticsResponse)
def get_session_by_session_statistics(db: Session = Depends(get_db)):
    """
    Get session-by-session enrollment statistics for each country.
    
    This endpoint joins course_search_log -> course -> program -> campus -> intake
    to get enrollment statistics grouped by country and session (intake + year).
    
    Returns:
        SessionStatisticsResponse with session-wise statistics for each country
    """
    try:
        session_stats = crud_course_search_log.get_session_by_session_statistics(db)
        return SessionStatisticsResponse(session_statistics=session_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving session statistics: {str(e)}"
        )

@router.get("/statistics/university-wise", response_model=UniversityStatisticsResponse)
def get_university_wise_statistics(db: Session = Depends(get_db)):
    """
    Get university-wise statistics showing total and successful student counts.
    
    This endpoint joins course_search_log -> course -> program -> campus -> university
    to get statistics grouped by university. All campuses of a university are aggregated
    together regardless of their countries.
    
    Returns:
        UniversityStatisticsResponse with university-wise statistics
    """
    try:
        university_stats = crud_course_search_log.get_university_wise_statistics(db)
        return UniversityStatisticsResponse(university_stats=university_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving university statistics: {str(e)}"
        )

@router.get("/statistics/country-wise/{consultant_id}", response_model=CountryStatisticsResponse)
def get_country_wise_statistics_by_consultant(consultant_id: int, db: Session = Depends(get_db)):
    """
    Get country-wise statistics for students assigned to a specific consultant.
    
    This endpoint joins course_search_log -> student_consultant -> course -> program -> campus
    to get statistics grouped by country for students assigned to the specified consultant.
    
    Args:
        consultant_id: ID of the consultant to filter by
        
    Returns:
        CountryStatisticsResponse with country-wise statistics for the consultant's students
    """
    try:
        country_stats = crud_course_search_log.get_country_wise_statistics_by_consultant(db, consultant_id)
        return CountryStatisticsResponse(country_stats=country_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving country statistics for consultant {consultant_id}: {str(e)}"
        )

@router.get("/statistics/session-wise/{consultant_id}", response_model=SessionStatisticsResponse)
def get_session_by_session_statistics_by_consultant(consultant_id: int, db: Session = Depends(get_db)):
    """
    Get session-by-session enrollment statistics for students assigned to a specific consultant.
    
    This endpoint joins course_search_log -> student_consultant -> course -> program -> campus -> intake
    to get enrollment statistics grouped by country and session for students assigned to the specified consultant.
    
    Args:
        consultant_id: ID of the consultant to filter by
        
    Returns:
        SessionStatisticsResponse with session-wise statistics for the consultant's students
    """
    try:
        session_stats = crud_course_search_log.get_session_by_session_statistics_by_consultant(db, consultant_id)
        return SessionStatisticsResponse(session_statistics=session_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving session statistics for consultant {consultant_id}: {str(e)}"
        )

@router.get("/statistics/university-wise/{consultant_id}", response_model=UniversityStatisticsResponse)
def get_university_wise_statistics_by_consultant(consultant_id: int, db: Session = Depends(get_db)):
    """
    Get university-wise statistics for students assigned to a specific consultant.
    
    This endpoint joins course_search_log -> student_consultant -> course -> program -> campus -> university
    to get statistics grouped by university for students assigned to the specified consultant.
    
    Args:
        consultant_id: ID of the consultant to filter by
        
    Returns:
        UniversityStatisticsResponse with university-wise statistics for the consultant's students
    """
    try:
        university_stats = crud_course_search_log.get_university_wise_statistics_by_consultant(db, consultant_id)
        return UniversityStatisticsResponse(university_stats=university_stats)
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error retrieving university statistics for consultant {consultant_id}: {str(e)}"
        ) 