# Course Search Log API Documentation

## Overview
The Course Search Log API allows tracking and managing course search activities for students. This API enables consultants to log when students shortlist courses, add notes, and manage search history.

## Base URL
```
http://localhost:8000/api/v1/course-search-logs
```

## Authentication
All endpoints require authentication. Include the authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Endpoints

### 1. Create Course Search Log
**POST** `/api/v1/course-search-logs/`

Creates a new course search log entry when a student shortlists a course.

#### Request Body
```json
{
  "student_id": 1,
  "course_id": 5,
  "intake_id": 3,
  "user_id": 2,
  "shortlist_date": "2024-01-15T10:30:00Z",
  "notes": "Student interested in this course for fall intake"
}
```

#### Request Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `student_id` | integer | Yes | ID of the student who shortlisted the course |
| `course_id` | integer | Yes | ID of the course being shortlisted |
| `intake_id` | integer | Yes | ID of the intake period |
| `user_id` | integer | Yes | ID of the consultant/user creating the log |
| `shortlist_date` | datetime | No | Date and time when course was shortlisted |
| `notes` | string | No | Additional notes about the shortlist |

#### Response (201 Created)
```json
{
  "id": 1,
  "student_id": 1,
  "course_id": 5,
  "intake_id": 3,
  "user_id": 2,
  "shortlist_date": "2024-01-15T10:30:00Z",
  "notes": "Student interested in this course for fall intake"
}
```

#### Error Responses
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Missing or invalid authentication token
- **422 Unprocessable Entity**: Validation errors in request body

---

### 2. Get All Course Search Logs
**GET** `/api/v1/course-search-logs/`

Retrieves a paginated list of all course search logs.

#### Query Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `skip` | integer | 0 | Number of records to skip for pagination |
| `limit` | integer | 100 | Maximum number of records to return |

#### Example Request
```
GET /api/v1/course-search-logs/?skip=0&limit=10
```

#### Response (200 OK)
```json
[
  {
    "id": 1,
    "student_id": 1,
    "course_id": 5,
    "intake_id": 3,
    "user_id": 2,
    "shortlist_date": "2024-01-15T10:30:00Z",
    "notes": "Student interested in this course for fall intake"
  },
  {
    "id": 2,
    "student_id": 1,
    "course_id": 8,
    "intake_id": 4,
    "user_id": 2,
    "shortlist_date": "2024-01-16T14:20:00Z",
    "notes": "Backup option for spring intake"
  }
]
```

#### Error Responses
- **401 Unauthorized**: Missing or invalid authentication token

---

### 3. Get Course Search Logs by Student ID
**GET** `/api/v1/course-search-logs/student/{student_id}`

Retrieves all course search logs for a specific student.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `student_id` | integer | Yes | ID of the student |

#### Query Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `skip` | integer | 0 | Number of records to skip for pagination |
| `limit` | integer | 100 | Maximum number of records to return |

#### Example Request
```
GET /api/v1/course-search-logs/student/1?skip=0&limit=10
```

#### Response (200 OK)
```json
[
  {
    "id": 1,
    "student_id": 1,
    "course_id": 5,
    "intake_id": 3,
    "user_id": 2,
    "shortlist_date": "2024-01-15T10:30:00Z",
    "notes": "Student interested in this course for fall intake"
  },
  {
    "id": 2,
    "student_id": 1,
    "course_id": 8,
    "intake_id": 4,
    "user_id": 2,
    "shortlist_date": "2024-01-16T14:20:00Z",
    "notes": "Backup option for spring intake"
  }
]
```

#### Error Responses
- **401 Unauthorized**: Missing or invalid authentication token

---

### 4. Get Course Search Log by ID
**GET** `/api/v1/course-search-logs/{log_id}`

Retrieves a specific course search log by its ID.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `log_id` | integer | Yes | ID of the course search log |

#### Example Request
```
GET /api/v1/course-search-logs/1
```

#### Response (200 OK)
```json
{
  "id": 1,
  "student_id": 1,
  "course_id": 5,
  "intake_id": 3,
  "user_id": 2,
  "shortlist_date": "2024-01-15T10:30:00Z",
  "notes": "Student interested in this course for fall intake"
}
```

#### Error Responses
- **401 Unauthorized**: Missing or invalid authentication token
- **404 Not Found**: Course search log not found

---

### 4. Update Course Search Log
**PUT** `/api/v1/course-search-logs/{log_id}`

Updates an existing course search log entry.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `log_id` | integer | Yes | ID of the course search log to update |

#### Request Body
```json
{
  "student_id": 1,
  "course_id": 5,
  "intake_id": 3,
  "user_id": 2,
  "shortlist_date": "2024-01-15T10:30:00Z",
  "notes": "Updated notes: Student confirmed interest in this course"
}
```

#### Response (200 OK)
```json
{
  "id": 1,
  "student_id": 1,
  "course_id": 5,
  "intake_id": 3,
  "user_id": 2,
  "shortlist_date": "2024-01-15T10:30:00Z",
  "notes": "Updated notes: Student confirmed interest in this course"
}
```

#### Error Responses
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Missing or invalid authentication token
- **404 Not Found**: Course search log not found
- **422 Unprocessable Entity**: Validation errors in request body

---

### 5. Delete Course Search Log
**DELETE** `/api/v1/course-search-logs/{log_id}`

Deletes a course search log entry.

#### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `log_id` | integer | Yes | ID of the course search log to delete |

#### Example Request
```
DELETE /api/v1/course-search-logs/1
```

#### Response (200 OK)
```json
{
  "ok": true
}
```

#### Error Responses
- **401 Unauthorized**: Missing or invalid authentication token
- **404 Not Found**: Course search log not found

---

## Data Models

### CourseSearchLogCreate
```json
{
  "student_id": "integer (required)",
  "course_id": "integer (required)",
  "intake_id": "integer (required)",
  "user_id": "integer (required)",
  "shortlist_date": "datetime (optional)",
  "notes": "string (optional)"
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
  "notes": "string"
}
```

---

## Database Schema

### course_search_log Table
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique identifier |
| `student_id` | INTEGER | FOREIGN KEY, NOT NULL | References students.id |
| `course_id` | INTEGER | FOREIGN KEY, NOT NULL | References courses.id |
| `intake_id` | INTEGER | FOREIGN KEY, NOT NULL | References intakes.id |
| `user_id` | INTEGER | FOREIGN KEY, NOT NULL | References consultants.id |
| `shortlist_date` | TIMESTAMP | NULL | Date and time of shortlist |
| `notes` | TEXT | NULL | Additional notes |

---

## Usage Examples

### Frontend Integration Examples

#### 1. Create a Course Search Log (JavaScript)
```javascript
const createCourseSearchLog = async (logData) => {
  try {
    const response = await fetch('/api/v1/course-search-logs/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        student_id: 1,
        course_id: 5,
        intake_id: 3,
        user_id: 2,
        shortlist_date: new Date().toISOString(),
        notes: "Student shortlisted this course"
      })
    });
    
    if (response.ok) {
      const log = await response.json();
      console.log('Course search log created:', log);
    }
  } catch (error) {
    console.error('Error creating course search log:', error);
  }
};
```

#### 2. Get Course Search Logs for a Student (JavaScript)
```javascript
const getStudentCourseLogs = async (studentId, skip = 0, limit = 10) => {
  try {
    const response = await fetch(`/api/v1/course-search-logs/student/${studentId}?skip=${skip}&limit=${limit}`, {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    });
    
    if (response.ok) {
      const logs = await response.json();
      return logs; // Already filtered by student_id
    }
  } catch (error) {
    console.error('Error fetching course search logs:', error);
  }
};
```

#### 3. Update Course Search Log (JavaScript)
```javascript
const updateCourseSearchLog = async (logId, updatedData) => {
  try {
    const response = await fetch(`/api/v1/course-search-logs/${logId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(updatedData)
    });
    
    if (response.ok) {
      const updatedLog = await response.json();
      console.log('Course search log updated:', updatedLog);
    }
  } catch (error) {
    console.error('Error updating course search log:', error);
  }
};
```

---

## Error Handling

### Common Error Codes
- **400 Bad Request**: Invalid request format or missing required fields
- **401 Unauthorized**: Missing or invalid authentication token
- **404 Not Found**: Resource not found
- **422 Unprocessable Entity**: Validation errors in request data
- **500 Internal Server Error**: Server-side error

### Error Response Format
```json
{
  "detail": "Error message description"
}
```

---

## Best Practices

1. **Authentication**: Always include valid JWT token in Authorization header
2. **Validation**: Validate all required fields before sending requests
3. **Pagination**: Use skip and limit parameters for large datasets
4. **Error Handling**: Implement proper error handling for all API calls
5. **Data Integrity**: Ensure foreign key relationships are valid before creating logs

---

## Rate Limiting
- Standard rate limiting applies to all endpoints
- Recommended: Maximum 100 requests per minute per user

---

## Support
For technical support or questions about this API, please contact the development team. 