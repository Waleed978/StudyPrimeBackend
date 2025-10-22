# Course Search Log API Documentation - Updated

## Overview
The Course Search Log API has been updated to include a new `course_status` field that tracks whether a course application was successful or unsuccessful. This field has a default value of 'unsuccessful' and can only accept 'successful' or 'unsuccessful' values.

## Database Schema Changes

### New Column Added
- **course_status**: TEXT field with default value 'unsuccessful'
- **Constraint**: CHECK constraint ensuring values are either 'successful' or 'unsuccessful'
- **Default**: 'unsuccessful'

### Updated Table Structure
```sql
CREATE TABLE course_search_log (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    intake_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    shortlist_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    course_status TEXT DEFAULT 'unsuccessful' CHECK (course_status IN ('successful', 'unsuccessful')),
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (intake_id) REFERENCES intakes(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES consultants(id) ON DELETE CASCADE,
    CONSTRAINT unique_course_student_intake UNIQUE (course_id, student_id, intake_id)
);
```

## API Endpoints

### Base URL
```
/api/v1/course-search-logs
```

### 1. Create Course Search Log
**POST** `/`

Creates a new course search log entry.

**Request Body:**
```json
{
    "student_id": 1,
    "course_id": 1,
    "intake_id": 1,
    "user_id": 1,
    "shortlist_date": "2024-01-15T10:30:00Z",
    "notes": "Student interested in this course",
    "course_status": "unsuccessful"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Course search log created successfully",
    "log": {
        "id": 1,
        "student_id": 1,
        "course_id": 1,
        "intake_id": 1,
        "user_id": 1,
        "shortlist_date": "2024-01-15T10:30:00Z",
        "notes": "Student interested in this course",
        "course_status": "unsuccessful"
    },
    "existing_log": null,
    "error": null
}
```

### 2. Get All Course Search Logs
**GET** `/`

Retrieves all course search logs with pagination.

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "student_id": 1,
        "course_id": 1,
        "intake_id": 1,
        "user_id": 1,
        "shortlist_date": "2024-01-15T10:30:00Z",
        "notes": "Student interested in this course",
        "course_status": "unsuccessful"
    }
]
```

### 3. Get Course Search Logs by Student
**GET** `/student/{student_id}`

Retrieves all course search logs for a specific student.

**Path Parameters:**
- `student_id`: ID of the student

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "student_id": 1,
        "course_id": 1,
        "intake_id": 1,
        "user_id": 1,
        "shortlist_date": "2024-01-15T10:30:00Z",
        "notes": "Student interested in this course",
        "course_status": "unsuccessful"
    }
]
```

### 4. Get Single Course Search Log
**GET** `/{log_id}`

Retrieves a specific course search log by ID.

**Path Parameters:**
- `log_id`: ID of the course search log

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "course_id": 1,
    "intake_id": 1,
    "user_id": 1,
    "shortlist_date": "2024-01-15T10:30:00Z",
    "notes": "Student interested in this course",
    "course_status": "unsuccessful"
}
```

### 5. Update Course Search Log (General Update)
**PUT** `/{log_id}`

Updates a course search log with any combination of fields (excluding course_status).

**Request Body:**
```json
{
    "shortlist_date": "2024-01-16T14:30:00Z",
    "notes": "Updated notes about the course",
    "course_status": "successful"
}
```

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "course_id": 1,
    "intake_id": 1,
    "user_id": 1,
    "shortlist_date": "2024-01-16T14:30:00Z",
    "notes": "Updated notes about the course",
    "course_status": "successful"
}
```

### 6. Update Course Status Only
**PATCH** `/{log_id}/status`

Updates only the course_status field of a course search log.

**Request Body:**
```json
{
    "course_status": "successful"
}
```

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "course_id": 1,
    "intake_id": 1,
    "user_id": 1,
    "shortlist_date": "2024-01-15T10:30:00Z",
    "notes": "Student interested in this course",
    "course_status": "successful"
}
```

### 7. Delete Course Search Log
**DELETE** `/{log_id}`

Deletes a course search log by ID.

**Path Parameters:**
- `log_id`: ID of the course search log

**Response:**
```json
{
    "ok": true
}
```

### 8. Get Country-wise Statistics
**GET** `/statistics/country-wise`

Retrieves country-wise statistics showing total and successful student counts.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `course` → `program` → `campus`
- Groups data by country from the campus table
- Counts total students and successful students per country

**Response:**
```json
{
    "country_stats": [
        {
            "country": "India",
            "total": 31,
            "successful": 18
        },
        {
            "country": "USA",
            "total": 22,
            "successful": 11
        },
        {
            "country": "UK",
            "total": 18,
            "successful": 9
        },
        {
            "country": "Canada",
            "total": 14,
            "successful": 7
        },
        {
            "country": "Australia",
            "total": 10,
            "successful": 5
        }
    ]
}
```

### 9. Get Session-wise Statistics
**GET** `/statistics/session-wise`

Retrieves session-by-session enrollment statistics for each country.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `course` → `program` → `campus` → `intake`
- Groups data by country and session (intake month + year)
- Shows distinct sessions per country and enrollment counts for each session
- Includes sessions with 0 enrollments
- Sessions are sorted by year, then by month within each country

**Response:**
```json
{
    "session_statistics": [
        {
            "country": "Pakistan",
            "sessions": [
                {
                    "intake": "September",
                    "year": 2025,
                    "enrollment_count": 45
                },
                {
                    "intake": "January",
                    "year": 2026,
                    "enrollment_count": 0
                },
                {
                    "intake": "May",
                    "year": 2026,
                    "enrollment_count": 32
                }
            ]
        },
        {
            "country": "India",
            "sessions": [
                {
                    "intake": "May",
                    "year": 2025,
                    "enrollment_count": 78
                },
                {
                    "intake": "September",
                    "year": 2025,
                    "enrollment_count": 0
                }
            ]
        }
    ]
}
```

### 10. Get University-wise Statistics
**GET** `/statistics/university-wise`

Retrieves university-wise statistics showing total and successful student counts.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `course` → `program` → `campus` → `university`
- Groups data by university, aggregating all campuses of a university together
- Shows total applications and successful enrollments per university
- Universities are sorted by total count (descending)

**Response:**
```json
{
    "university_stats": [
        {
            "university": "MIT",
            "total": 150,
            "successful": 120
        },
        {
            "university": "Harvard",
            "total": 200,
            "successful": 180
        },
        {
            "university": "Oxford",
            "total": 100,
            "successful": 85
        },
        {
            "university": "Stanford",
            "total": 80,
            "successful": 70
        }
    ]
}
```

### 11. Get Country-wise Statistics by Consultant
**GET** `/statistics/country-wise/{consultant_id}`

Retrieves country-wise statistics for students assigned to a specific consultant.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `student_consultant` → `course` → `program` → `campus`
- Filters data to only include students assigned to the specified consultant
- Groups data by country and shows total/successful counts for the consultant's students
- Countries are sorted by total count (descending)

**Path Parameters:**
- `consultant_id`: ID of the consultant to filter by

**Response:**
```json
{
    "country_stats": [
        {
            "country": "India",
            "total": 15,
            "successful": 12
        },
        {
            "country": "USA",
            "total": 10,
            "successful": 8
        },
        {
            "country": "UK",
            "total": 5,
            "successful": 4
        }
    ]
}
```

### 12. Get Session-wise Statistics by Consultant
**GET** `/statistics/session-wise/{consultant_id}`

Retrieves session-by-session enrollment statistics for students assigned to a specific consultant.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `student_consultant` → `course` → `program` → `campus` → `intake`
- Filters data to only include students assigned to the specified consultant
- Groups data by country and session (intake month + year)
- Shows enrollment counts for each session for the consultant's students
- Sessions are sorted by year, then by month within each country

**Path Parameters:**
- `consultant_id`: ID of the consultant to filter by

**Response:**
```json
{
    "session_statistics": [
        {
            "country": "Pakistan",
            "sessions": [
                {
                    "intake": "September",
                    "year": 2025,
                    "enrollment_count": 8
                },
                {
                    "intake": "January",
                    "year": 2026,
                    "enrollment_count": 0
                }
            ]
        }
    ]
}
```

### 13. Get University-wise Statistics by Consultant
**GET** `/statistics/university-wise/{consultant_id}`

Retrieves university-wise statistics for students assigned to a specific consultant.

**Description:**
This endpoint performs complex joins across multiple tables:
- `course_search_log` → `student_consultant` → `course` → `program` → `campus` → `university`
- Filters data to only include students assigned to the specified consultant
- Groups data by university, aggregating all campuses of a university together
- Shows total applications and successful enrollments per university for the consultant's students
- Universities are sorted by total count (descending)

**Path Parameters:**
- `consultant_id`: ID of the consultant to filter by

**Response:**
```json
{
    "university_stats": [
        {
            "university": "MIT",
            "total": 25,
            "successful": 20
        },
        {
            "university": "Harvard",
            "total": 15,
            "successful": 12
        },
        {
            "university": "Oxford",
            "total": 10,
            "successful": 8
        }
    ]
}
```

## Data Models

### CourseSearchLogCreate
```json
{
    "student_id": "integer (required)",
    "course_id": "integer (required)",
    "intake_id": "integer (required)",
    "user_id": "integer (required)",
    "shortlist_date": "datetime (optional)",
    "notes": "string (optional)",
    "course_status": "string (optional, default: 'unsuccessful')"
}
```

### CourseSearchLogUpdate
```json
{
    "shortlist_date": "datetime (optional)",
    "notes": "string (optional)",
    "course_status": "string (optional)"
}
```

### CourseSearchLogUpdateWithStatus
```json
{
    "course_status": "string (required, 'successful' or 'unsuccessful')"
}
```

### CourseSearchLogRead
```json
{
    "id": "integer",
    "student_id": "integer",
    "course_id": "integer",
    "intake_id": "integer",
    "user_id": "integer",
    "shortlist_date": "datetime",
    "notes": "string",
    "course_status": "string ('successful' or 'unsuccessful')"
}
```

### CountryStatistic
```json
{
    "country": "string",
    "total": "integer",
    "successful": "integer"
}
```

### CountryStatisticsResponse
```json
{
    "country_stats": "array of CountryStatistic objects"
}
```

### SessionStatistic
```json
{
    "intake": "string (month name)",
    "year": "integer",
    "enrollment_count": "integer"
}
```

### CountrySessionStatistics
```json
{
    "country": "string",
    "sessions": "array of SessionStatistic objects"
}
```

### SessionStatisticsResponse
```json
{
    "session_statistics": "array of CountrySessionStatistics objects"
}
```

### UniversityStatistic
```json
{
    "university": "string",
    "total": "integer",
    "successful": "integer"
}
```

### UniversityStatisticsResponse
```json
{
    "university_stats": "array of UniversityStatistic objects"
}
```

## Error Responses

### 400 Bad Request
```json
{
    "detail": "No fields provided for update"
}
```

### 404 Not Found
```json
{
    "detail": "Course search log not found"
}
```

### 409 Conflict
```json
{
    "detail": "This course is already added for this intake against this student"
}
```

## Usage Examples

### Example 1: Create a new course search log
```bash
curl -X POST "http://localhost:8000/api/v1/course-search-logs/" \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": 1,
    "course_id": 1,
    "intake_id": 1,
    "user_id": 1,
    "notes": "Student is very interested in this course",
    "course_status": "unsuccessful"
  }'
```

### Example 2: Update course status to successful
```bash
curl -X PATCH "http://localhost:8000/api/v1/course-search-logs/1/status" \
  -H "Content-Type: application/json" \
  -d '{
    "course_status": "successful"
  }'
```

### Example 3: Update multiple fields
```bash
curl -X PUT "http://localhost:8000/api/v1/course-search-logs/1" \
  -H "Content-Type: application/json" \
  -d '{
    "notes": "Student has been accepted to this course",
    "course_status": "successful"
  }'
```

### Example 4: Get all logs for a student
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/student/1"
```

### Example 5: Get country-wise statistics
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/country-wise"
```

### Example 6: Get session-wise statistics
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/session-wise"
```

### Example 7: Get university-wise statistics
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/university-wise"
```

### Example 8: Get country-wise statistics by consultant
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/country-wise/123"
```

### Example 9: Get session-wise statistics by consultant
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/session-wise/123"
```

### Example 10: Get university-wise statistics by consultant
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/university-wise/123"
```

## Migration Notes

1. **Database Migration Required**: You need to run the SQL commands provided at the beginning of this document to add the `course_status` column to your existing `course_search_log` table.

2. **Backward Compatibility**: Existing records will automatically get the default value 'unsuccessful' for the new `course_status` field.

3. **Validation**: The API now validates that `course_status` can only be 'successful' or 'unsuccessful'.

4. **Unique Constraint**: The existing unique constraint on `(student_id, course_id, intake_id)` remains in place to prevent duplicate entries.

## Key Features

- **Default Status**: New entries default to 'unsuccessful' status
- **Status Validation**: Only 'successful' or 'unsuccessful' values are allowed
- **Flexible Updates**: Two update endpoints - one for general updates, one specifically for status updates
- **Backward Compatibility**: Existing functionality remains unchanged
- **Data Integrity**: Database constraints ensure data consistency
