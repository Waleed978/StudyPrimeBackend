# Student Consultants API Documentation

This document provides comprehensive documentation for the Student Consultants API endpoints, which manage the relationship between students and consultants.

## Table Structure

The `student_consultants` table has the following structure:
```sql
CREATE TABLE student_consultants (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL,
    consultant_user_id INTEGER NOT NULL,
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (consultant_user_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT unique_student_consultant UNIQUE (student_id, consultant_user_id)
);
```

## API Endpoints

### Base URL
All endpoints are prefixed with `/api/v1/student-consultants`

### 1. Create Student Consultant Mapping

**Endpoint:** `POST /api/v1/student-consultants/`

**Description:** Creates a new mapping between a student and a consultant.

**Request Body:**
```json
{
    "student_id": 1,
    "consultant_user_id": 5
}
```

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "consultant_user_id": 5,
    "assigned_at": "2024-01-15T10:30:00Z"
}
```

**Status Codes:**
- `201 Created`: Successfully created
- `400 Bad Request`: Invalid data
- `409 Conflict`: Mapping already exists

### 2. List All Student Consultant Mappings

**Endpoint:** `GET /api/v1/student-consultants/`

**Description:** Retrieves all student-consultant mappings with pagination.

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "student_id": 1,
        "consultant_user_id": 5,
        "assigned_at": "2024-01-15T10:30:00Z"
    },
    {
        "id": 2,
        "student_id": 2,
        "consultant_user_id": 6,
        "assigned_at": "2024-01-16T14:20:00Z"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 3. Get Specific Student Consultant Mapping

**Endpoint:** `GET /api/v1/student-consultants/{student_consultant_id}`

**Description:** Retrieves a specific student-consultant mapping by ID.

**Path Parameters:**
- `student_consultant_id`: The ID of the mapping

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "consultant_user_id": 5,
    "assigned_at": "2024-01-15T10:30:00Z"
}
```

**Status Codes:**
- `200 OK`: Success
- `404 Not Found`: Mapping not found

### 4. Get Consultants by Student

**Endpoint:** `GET /api/v1/student-consultants/student/{student_id}`

**Description:** Retrieves all consultants assigned to a specific student.

**Path Parameters:**
- `student_id`: The ID of the student

**Response:**
```json
[
    {
        "id": 1,
        "student_id": 1,
        "consultant_user_id": 5,
        "assigned_at": "2024-01-15T10:30:00Z"
    },
    {
        "id": 3,
        "student_id": 1,
        "consultant_user_id": 7,
        "assigned_at": "2024-01-20T09:15:00Z"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 5. Get Students by Consultant

**Endpoint:** `GET /api/v1/student-consultants/consultant/{consultant_user_id}`

**Description:** Retrieves all students assigned to a specific consultant.

**Path Parameters:**
- `consultant_user_id`: The ID of the consultant user

**Response:**
```json
[
    {
        "id": 1,
        "student_id": 1,
        "consultant_user_id": 5,
        "assigned_at": "2024-01-15T10:30:00Z"
    },
    {
        "id": 2,
        "student_id": 2,
        "consultant_user_id": 5,
        "assigned_at": "2024-01-16T14:20:00Z"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 6. Update Student Consultant Mapping

**Endpoint:** `PUT /api/v1/student-consultants/{student_consultant_id}`

**Description:** Updates an existing student-consultant mapping.

**Path Parameters:**
- `student_consultant_id`: The ID of the mapping to update

**Request Body:**
```json
{
    "student_id": 1,
    "consultant_user_id": 8
}
```

**Response:**
```json
{
    "id": 1,
    "student_id": 1,
    "consultant_user_id": 8,
    "assigned_at": "2024-01-15T10:30:00Z"
}
```

**Status Codes:**
- `200 OK`: Successfully updated
- `404 Not Found`: Mapping not found
- `400 Bad Request`: Invalid data

### 7. Delete Student Consultant Mapping

**Endpoint:** `DELETE /api/v1/student-consultants/{student_consultant_id}`

**Description:** Deletes a student-consultant mapping.

**Path Parameters:**
- `student_consultant_id`: The ID of the mapping to delete

**Response:**
```json
{
    "message": "Student consultant mapping deleted successfully"
}
```

**Status Codes:**
- `200 OK`: Successfully deleted
- `404 Not Found`: Mapping not found

## Data Models

### StudentConsultantBase
```python
class StudentConsultantBase(BaseModel):
    student_id: int
    consultant_user_id: int
```

### StudentConsultantCreate
```python
class StudentConsultantCreate(StudentConsultantBase):
    pass
```

### StudentConsultantRead
```python
class StudentConsultantRead(StudentConsultantBase):
    id: int
    assigned_at: Optional[datetime] = None

    class Config:
        from_attributes = True
```

## Database Constraints

1. **Primary Key:** `id` - Auto-incrementing integer
2. **Foreign Keys:**
   - `student_id` references `students(id)` with CASCADE delete
   - `consultant_user_id` references `users(id)` with CASCADE delete
3. **Unique Constraint:** `(student_id, consultant_user_id)` - Prevents duplicate mappings
4. **Default Value:** `assigned_at` defaults to current timestamp

## Business Rules

1. **One-to-Many Relationship:** A student can be assigned to multiple consultants
2. **One-to-Many Relationship:** A consultant can be assigned to multiple students
3. **Unique Mapping:** Each student-consultant pair can only exist once
4. **Cascade Delete:** When a student or consultant is deleted, all related mappings are automatically deleted
5. **Automatic Timestamp:** The `assigned_at` field is automatically set when a mapping is created

## Error Handling

The API includes comprehensive error handling for:
- Invalid data formats
- Missing required fields
- Non-existent records
- Duplicate mappings
- Database constraint violations

## Usage Examples

### Assign a Consultant to a Student
```bash
curl -X POST "http://localhost:8000/api/v1/student-consultants/" \
     -H "Content-Type: application/json" \
     -d '{"student_id": 1, "consultant_user_id": 5}'
```

### Get All Consultants for a Student
```bash
curl -X GET "http://localhost:8000/api/v1/student-consultants/student/1"
```

### Get All Students for a Consultant
```bash
curl -X GET "http://localhost:8000/api/v1/student-consultants/consultant/5"
```

### Remove a Consultant Assignment
```bash
curl -X DELETE "http://localhost:8000/api/v1/student-consultants/1"
```

## Notes

- The `assigned_at` timestamp is automatically managed by the database
- The unique constraint prevents duplicate assignments
- Foreign key constraints ensure data integrity
- All endpoints follow RESTful conventions
- The API supports standard HTTP status codes for proper error handling 