from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.exceptions import add_exception_handlers
from app.api.v1 import (
    users, students, consultants, admins, academic_records, english_tests, work_experiences, documents,
    passport_details, student_preferences, emergency_contacts, addresses, lead_details, background_checks,
    universities, campuses, deposits, payment_plans, programs, courses, intakes,
    scholarships, qualification_requirements, assessment_modes, language_tests, language_requirements, language_waivers,
    course_search_logs, course_search, course_details, student_consultants
)

app = FastAPI(title="StudyPrime API", version="1.0.0")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exception handlers
add_exception_handlers(app)

# Register all routers
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(students.router, prefix="/api/v1/students", tags=["students"])
app.include_router(consultants.router, prefix="/api/v1/consultants", tags=["consultants"])
app.include_router(admins.router, prefix="/api/v1/admins", tags=["admins"])
app.include_router(academic_records.router, prefix="/api/v1/academic-records", tags=["academic_records"])
app.include_router(english_tests.router, prefix="/api/v1/english-tests", tags=["english_tests"])
app.include_router(work_experiences.router, prefix="/api/v1/work-experiences", tags=["work_experiences"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["documents"])
app.include_router(passport_details.router, prefix="/api/v1/passport-details", tags=["passport_details"])
app.include_router(student_preferences.router, prefix="/api/v1/student-preferences", tags=["student_preferences"])
app.include_router(emergency_contacts.router, prefix="/api/v1/emergency-contacts", tags=["emergency_contacts"])
app.include_router(addresses.router, prefix="/api/v1/addresses", tags=["addresses"])
app.include_router(lead_details.router, prefix="/api/v1/lead-details", tags=["lead_details"])
app.include_router(background_checks.router, prefix="/api/v1/background-checks", tags=["background_checks"])
app.include_router(universities.router, prefix="/api/v1/universities", tags=["universities"])
app.include_router(campuses.router, prefix="/api/v1/campuses", tags=["campuses"])
app.include_router(deposits.router, prefix="/api/v1/deposits", tags=["deposits"])
app.include_router(payment_plans.router, prefix="/api/v1/payment-plans", tags=["payment_plans"])
app.include_router(programs.router, prefix="/api/v1/programs", tags=["programs"])
app.include_router(courses.router, prefix="/api/v1/courses", tags=["courses"])
app.include_router(intakes.router, prefix="/api/v1/intakes", tags=["intakes"])
app.include_router(scholarships.router, prefix="/api/v1/scholarships", tags=["scholarships"])
app.include_router(qualification_requirements.router, prefix="/api/v1/qualification-requirements", tags=["qualification_requirements"])
app.include_router(assessment_modes.router, prefix="/api/v1/assessment-modes", tags=["assessment_modes"])
app.include_router(language_tests.router, prefix="/api/v1/language-tests", tags=["language_tests"])
app.include_router(language_requirements.router, prefix="/api/v1/language-requirements", tags=["language_requirements"])
app.include_router(language_waivers.router, prefix="/api/v1/language-waivers", tags=["language_waivers"])
app.include_router(course_search_logs.router, prefix="/api/v1/course-search-logs", tags=["course_search_logs"])
app.include_router(course_search.router, prefix="/api/v1/course-search", tags=["course_search"])
app.include_router(course_details.router, prefix="/api/v1/course-details", tags=["course_details"])
app.include_router(student_consultants.router, prefix="/api/v1/student-consultants", tags=["student_consultants"]) 