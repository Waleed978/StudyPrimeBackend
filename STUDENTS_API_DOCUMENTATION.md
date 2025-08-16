# Students API Documentation

This document provides comprehensive documentation for the Students API endpoints, which manage student data and their relationships.

## Table Structure

The `students` table has the following structure:
```sql
CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    given_name VARCHAR NOT NULL,
    last_name VARCHAR NOT NULL,
    mobile_number VARCHAR NOT NULL,
    email VARCHAR NOT NULL,
    gender VARCHAR,
    date_of_birth DATE,
    marital_status VARCHAR,
    nationality VARCHAR,
    place_of_birth VARCHAR,
    highest_qualification VARCHAR,
    study_gap_years NUMERIC,
    total_years_of_education NUMERIC,
    has_work_experience BOOLEAN,
    personal_notes VARCHAR
);
```

## API Endpoints

### Base URL
All endpoints are prefixed with `/api/v1/students`

### 1. Create Student

**Endpoint:** `POST /api/v1/students/`

**Description:** Creates a new student record.

**Request Body:**
```json
{
    "given_name": "John",
    "last_name": "Doe",
    "mobile_number": "+1234567890",
    "email": "john.doe@example.com",
    "gender": "Male",
    "date_of_birth": "1995-05-15",
    "marital_status": "Single",
    "nationality": "American",
    "place_of_birth": "New York",
    "highest_qualification": "Bachelor's Degree",
    "study_gap_years": 2.5,
    "total_years_of_education": 16.0,
    "has_work_experience": true,
    "personal_notes": "Interested in computer science programs"
}
```

**Response:**
```json
{
    "id": 1,
    "given_name": "John",
    "last_name": "Doe",
    "mobile_number": "+1234567890",
    "email": "john.doe@example.com",
    "gender": "Male",
    "date_of_birth": "1995-05-15",
    "marital_status": "Single",
    "nationality": "American",
    "place_of_birth": "New York",
    "highest_qualification": "Bachelor's Degree",
    "study_gap_years": 2.5,
    "total_years_of_education": 16.0,
    "has_work_experience": true,
    "personal_notes": "Interested in computer science programs"
}
```

**Status Codes:**
- `201 Created`: Successfully created
- `400 Bad Request`: Invalid data
- `409 Conflict`: Email already exists

### 2. List All Students

**Endpoint:** `GET /api/v1/students/`

**Description:** Retrieves all students with pagination.

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "given_name": "John",
        "last_name": "Doe",
        "mobile_number": "+1234567890",
        "email": "john.doe@example.com",
        "gender": "Male",
        "date_of_birth": "1995-05-15",
        "marital_status": "Single",
        "nationality": "American",
        "place_of_birth": "New York",
        "highest_qualification": "Bachelor's Degree",
        "study_gap_years": 2.5,
        "total_years_of_education": 16.0,
        "has_work_experience": true,
        "personal_notes": "Interested in computer science programs"
    },
    {
        "id": 2,
        "given_name": "Jane",
        "last_name": "Smith",
        "mobile_number": "+1234567891",
        "email": "jane.smith@example.com",
        "gender": "Female",
        "date_of_birth": "1998-08-20",
        "marital_status": "Single",
        "nationality": "Canadian",
        "place_of_birth": "Toronto",
        "highest_qualification": "High School Diploma",
        "study_gap_years": 1.0,
        "total_years_of_education": 12.0,
        "has_work_experience": false,
        "personal_notes": "Interested in business programs"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 3. Get Students by IDs ⭐

**Endpoint:** `POST /api/v1/students/by-ids`

**Description:** Retrieves multiple students by their IDs. Accepts a list of student IDs and returns the corresponding student data.

**Request Body:**
```json
[1, 2, 3, 5, 8]
```

**Response:**
```json
[
    {
        "id": 1,
        "given_name": "John",
        "last_name": "Doe",
        "mobile_number": "+1234567890",
        "email": "john.doe@example.com",
        "gender": "Male",
        "date_of_birth": "1995-05-15",
        "marital_status": "Single",
        "nationality": "American",
        "place_of_birth": "New York",
        "highest_qualification": "Bachelor's Degree",
        "study_gap_years": 2.5,
        "total_years_of_education": 16.0,
        "has_work_experience": true,
        "personal_notes": "Interested in computer science programs"
    },
    {
        "id": 2,
        "given_name": "Jane",
        "last_name": "Smith",
        "mobile_number": "+1234567891",
        "email": "jane.smith@example.com",
        "gender": "Female",
        "date_of_birth": "1998-08-20",
        "marital_status": "Single",
        "nationality": "Canadian",
        "place_of_birth": "Toronto",
        "highest_qualification": "High School Diploma",
        "study_gap_years": 1.0,
        "total_years_of_education": 12.0,
        "has_work_experience": false,
        "personal_notes": "Interested in business programs"
    }
]
```

**Status Codes:**
- `200 OK`: Success
- `400 Bad Request`: Invalid data format

**Notes:**
- Only returns students that exist in the database
- If some IDs don't exist, they are simply ignored
- Returns an empty array if no valid IDs are provided
- Order of results may not match the order of input IDs

### 4. Get Specific Student

**Endpoint:** `GET /api/v1/students/{student_id}`

**Description:** Retrieves a specific student by ID.

**Path Parameters:**
- `student_id`: The ID of the student

**Response:**
```json
{
    "id": 1,
    "given_name": "John",
    "last_name": "Doe",
    "mobile_number": "+1234567890",
    "email": "john.doe@example.com",
    "gender": "Male",
    "date_of_birth": "1995-05-15",
    "marital_status": "Single",
    "nationality": "American",
    "place_of_birth": "New York",
    "highest_qualification": "Bachelor's Degree",
    "study_gap_years": 2.5,
    "total_years_of_education": 16.0,
    "has_work_experience": true,
    "personal_notes": "Interested in computer science programs"
}
```

**Status Codes:**
- `200 OK`: Success
- `404 Not Found`: Student not found

### 5. Update Student

**Endpoint:** `PUT /api/v1/students/{student_id}`

**Description:** Updates an existing student record.

**Path Parameters:**
- `student_id`: The ID of the student to update

**Request Body:**
```json
{
    "given_name": "John Updated",
    "last_name": "Doe Updated",
    "mobile_number": "+1234567899",
    "email": "john.doe.updated@example.com",
    "gender": "Male",
    "date_of_birth": "1995-05-15",
    "marital_status": "Married",
    "nationality": "American",
    "place_of_birth": "New York",
    "highest_qualification": "Master's Degree",
    "study_gap_years": 1.0,
    "total_years_of_education": 18.0,
    "has_work_experience": true,
    "personal_notes": "Updated interests in data science"
}
```

**Response:**
```json
{
    "id": 1,
    "given_name": "John Updated",
    "last_name": "Doe Updated",
    "mobile_number": "+1234567899",
    "email": "john.doe.updated@example.com",
    "gender": "Male",
    "date_of_birth": "1995-05-15",
    "marital_status": "Married",
    "nationality": "American",
    "place_of_birth": "New York",
    "highest_qualification": "Master's Degree",
    "study_gap_years": 1.0,
    "total_years_of_education": 18.0,
    "has_work_experience": true,
    "personal_notes": "Updated interests in data science"
}
```

**Status Codes:**
- `200 OK`: Successfully updated
- `404 Not Found`: Student not found
- `400 Bad Request`: Invalid data

### 6. Delete Student

**Endpoint:** `DELETE /api/v1/students/{student_id}`

**Description:** Deletes a student record.

**Path Parameters:**
- `student_id`: The ID of the student to delete

**Response:**
```json
{
    "message": "Student deleted successfully"
}
```

**Status Codes:**
- `200 OK`: Successfully deleted
- `404 Not Found`: Student not found

## Data Models

### StudentBase
```python
class StudentBase(BaseModel):
    given_name: StrictStr
    last_name: StrictStr
    mobile_number: MobileStr
    email: EmailStr
    gender: Optional[str]
    date_of_birth: Optional[date]
    marital_status: Optional[str]
    nationality: Optional[str]
    place_of_birth: Optional[str]
    highest_qualification: Optional[str]
    study_gap_years: Optional[float]
    total_years_of_education: Optional[float]
    has_work_experience: Optional[bool]
    personal_notes: Optional[str]
```

### StudentCreate
```python
class StudentCreate(StudentBase):
    pass
```

### StudentRead
```python
class StudentRead(StudentBase):
    id: int

    class Config:
        from_attributes = True
```

## Database Constraints

1. **Primary Key:** `id` - Auto-incrementing integer
2. **Required Fields:**
   - `given_name` - Student's given name
   - `last_name` - Student's last name
   - `mobile_number` - Student's mobile number
   - `email` - Student's email address
3. **Data Types:**
   - `date_of_birth` - Date field
   - `study_gap_years` - Numeric field
   - `total_years_of_education` - Numeric field
   - `has_work_experience` - Boolean field

## Business Rules

1. **Required Information:** Given name, last name, mobile number, and email are mandatory
2. **Email Uniqueness:** Each student must have a unique email address
3. **Data Validation:** Mobile numbers must be at least 7 characters long
4. **Date Validation:** Date of birth must be a valid date
5. **Numeric Validation:** Study gap years and total years of education must be numeric values

## Error Handling

The API includes comprehensive error handling for:
- Invalid data formats
- Missing required fields
- Non-existent records
- Duplicate email addresses
- Database constraint violations

## Usage Examples

### Get Students by IDs
```bash
curl -X POST "http://localhost:8000/api/v1/students/by-ids" \
     -H "Content-Type: application/json" \
     -d '[1, 2, 3, 5, 8]'
```

### Get All Students
```bash
curl -X GET "http://localhost:8000/api/v1/students/"
```

### Create a New Student
```bash
curl -X POST "http://localhost:8000/api/v1/students/" \
     -H "Content-Type: application/json" \
     -d '{
       "given_name": "John",
       "last_name": "Doe",
       "mobile_number": "+1234567890",
       "email": "john.doe@example.com",
       "gender": "Male",
       "date_of_birth": "1995-05-15",
       "marital_status": "Single",
       "nationality": "American",
       "place_of_birth": "New York",
       "highest_qualification": "Bachelor'\''s Degree",
       "study_gap_years": 2.5,
       "total_years_of_education": 16.0,
       "has_work_experience": true,
       "personal_notes": "Interested in computer science programs"
     }'
```

### Get Specific Student
```bash
curl -X GET "http://localhost:8000/api/v1/students/1"
```

### Update Student
```bash
curl -X PUT "http://localhost:8000/api/v1/students/1" \
     -H "Content-Type: application/json" \
     -d '{
       "given_name": "John Updated",
       "last_name": "Doe Updated",
       "mobile_number": "+1234567899",
       "email": "john.doe.updated@example.com",
       "marital_status": "Married",
       "highest_qualification": "Master'\''s Degree"
     }'
```

### Delete Student
```bash
curl -X DELETE "http://localhost:8000/api/v1/students/1"
```

## Key Features

✅ **Bulk Student Retrieval** - The `/by-ids` endpoint allows fetching multiple students by their IDs  
✅ **Full CRUD Operations** - Create, Read, Update, Delete students  
✅ **Data Validation** - Comprehensive validation for all fields  
✅ **RESTful Design** - Follows REST conventions  
✅ **Error Handling** - Proper HTTP status codes and error messages  
✅ **Pagination Support** - For listing endpoints  
✅ **Flexible Updates** - Partial updates supported  

## Notes

- The `/by-ids` endpoint is perfect for bulk operations when you have a list of student IDs
- Only existing students are returned; non-existent IDs are ignored
- The order of results may not match the order of input IDs
- All endpoints follow RESTful conventions
- The API supports standard HTTP status codes for proper error handling 