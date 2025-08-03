# StudyPrime API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
The API uses Bearer token authentication. Most endpoints require authentication except for user registration and login.

### Getting an Access Token
1. Register a user or login to get an access token
2. Include the token in the Authorization header: `Authorization: Bearer <your_token>`

---

## API Endpoints

### 1. User Management

#### Register User
- **URL**: `POST /api/v1/users/register`
- **Description**: Create a new user account
- **Authentication**: Not required

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "securepassword123",
  "user_type": "student"
}
```

**Response (200):**
```json
{
  "id": 1,
  "username": "john_doe",
  "user_type": "student"
}
```

**Error Response (400):**
```json
{
  "detail": "Username already registered"
}
```

#### Login User
- **URL**: `POST /api/v1/users/login`
- **Description**: Authenticate user and get access token
- **Authentication**: Not required

**Request Body (form-data):**
```
username: john_doe
password: securepassword123
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Response (401):**
```json
{
  "detail": "Incorrect username or password"
}
```

#### Get Current User
- **URL**: `GET /api/v1/users/me`
- **Description**: Get current user information
- **Authentication**: Required

**Response (200):**
```json
{
  "id": 1,
  "username": "john_doe",
  "user_type": "student"
}
```

**Error Response (401):**
```json
{
  "detail": "Invalid token"
}
```

---

### 2. Student Management

#### Create Student
- **URL**: `POST /api/v1/students/`
- **Description**: Create a new student record
- **Authentication**: Required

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
  "nationality": "British",
  "place_of_birth": "London",
  "highest_qualification": "Bachelor's Degree",
  "study_gap_years": 2.5,
  "total_years_of_education": 16.0,
  "has_work_experience": true,
  "personal_notes": "Interested in Computer Science programs"
}
```

**Response (200):**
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
  "nationality": "British",
  "place_of_birth": "London",
  "highest_qualification": "Bachelor's Degree",
  "study_gap_years": 2.5,
  "total_years_of_education": 16.0,
  "has_work_experience": true,
  "personal_notes": "Interested in Computer Science programs"
}
```

#### Get All Students
- **URL**: `GET /api/v1/students/`
- **Description**: Get list of all students with pagination
- **Authentication**: Required

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response (200):**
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
    "nationality": "British",
    "place_of_birth": "London",
    "highest_qualification": "Bachelor's Degree",
    "study_gap_years": 2.5,
    "total_years_of_education": 16.0,
    "has_work_experience": true,
    "personal_notes": "Interested in Computer Science programs"
  }
]
```

#### Get Student by ID
- **URL**: `GET /api/v1/students/{student_id}`
- **Description**: Get specific student by ID
- **Authentication**: Required

**Response (200):**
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
  "nationality": "British",
  "place_of_birth": "London",
  "highest_qualification": "Bachelor's Degree",
  "study_gap_years": 2.5,
  "total_years_of_education": 16.0,
  "has_work_experience": true,
  "personal_notes": "Interested in Computer Science programs"
}
```

**Error Response (404):**
```json
{
  "detail": "Student not found"
}
```

#### Update Student
- **URL**: `PUT /api/v1/students/{student_id}`
- **Description**: Update student information
- **Authentication**: Required

**Request Body:** (Same as Create Student)

**Response (200):**
```json
{
  "id": 1,
  "given_name": "John",
  "last_name": "Smith",
  "mobile_number": "+1234567890",
  "email": "john.smith@example.com",
  "gender": "Male",
  "date_of_birth": "1995-05-15",
  "marital_status": "Married",
  "nationality": "British",
  "place_of_birth": "London",
  "highest_qualification": "Master's Degree",
  "study_gap_years": 1.0,
  "total_years_of_education": 18.0,
  "has_work_experience": true,
  "personal_notes": "Updated notes"
}
```

#### Delete Student
- **URL**: `DELETE /api/v1/students/{student_id}`
- **Description**: Delete a student record
- **Authentication**: Required

**Response (200):**
```json
{
  "message": "Student deleted successfully"
}
```

---

### 3. University Management

#### Create University
- **URL**: `POST /api/v1/universities/`
- **Description**: Create a new university record
- **Authentication**: Required

**Request Body:**
```json
{
  "university_name": "University of Oxford",
  "no_of_campuses": 3,
  "ranking_uk": 1,
  "ranking_global": 5
}
```

**Response (200):**
```json
{
  "id": 1,
  "university_name": "University of Oxford",
  "no_of_campuses": 3,
  "ranking_uk": 1,
  "ranking_global": 5
}
```

#### Get All Universities
- **URL**: `GET /api/v1/universities/`
- **Description**: Get list of all universities with pagination
- **Authentication**: Required

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response (200):**
```json
[
  {
    "id": 1,
    "university_name": "University of Oxford",
    "no_of_campuses": 3,
    "ranking_uk": 1,
    "ranking_global": 5
  },
  {
    "id": 2,
    "university_name": "University of Cambridge",
    "no_of_campuses": 2,
    "ranking_uk": 2,
    "ranking_global": 7
  }
]
```

#### Get University by ID
- **URL**: `GET /api/v1/universities/{university_id}`
- **Description**: Get specific university by ID
- **Authentication**: Required

**Response (200):**
```json
{
  "id": 1,
  "university_name": "University of Oxford",
  "no_of_campuses": 3,
  "ranking_uk": 1,
  "ranking_global": 5
}
```

#### Update University
- **URL**: `PUT /api/v1/universities/{university_id}`
- **Description**: Update university information
- **Authentication**: Required

**Request Body:** (Same as Create University)

**Response (200):**
```json
{
  "id": 1,
  "university_name": "University of Oxford",
  "no_of_campuses": 4,
  "ranking_uk": 1,
  "ranking_global": 3
}
```

#### Delete University
- **URL**: `DELETE /api/v1/universities/{university_id}`
- **Description**: Delete a university record
- **Authentication**: Required

**Response (200):**
```json
{
  "message": "University deleted successfully"
}
```

---

### 4. Course Management

#### Create Course
- **URL**: `POST /api/v1/courses/`
- **Description**: Create a new course record
- **Authentication**: Required

**Request Body:**
```json
{
  "course_name": "Computer Science",
  "duration_year": 3,
  "pre_reqs": "Mathematics A-Level",
  "program_id": 1
}
```

**Response (200):**
```json
{
  "id": 1,
  "course_name": "Computer Science",
  "duration_year": 3,
  "pre_reqs": "Mathematics A-Level",
  "program_id": 1
}
```

#### Get All Courses
- **URL**: `GET /api/v1/courses/`
- **Description**: Get list of all courses with pagination
- **Authentication**: Required

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response (200):**
```json
[
  {
    "id": 1,
    "course_name": "Computer Science",
    "duration_year": 3,
    "pre_reqs": "Mathematics A-Level",
    "program_id": 1
  }
]
```

#### Get Course by ID
- **URL**: `GET /api/v1/courses/{course_id}`
- **Description**: Get specific course by ID
- **Authentication**: Required

**Response (200):**
```json
{
  "id": 1,
  "course_name": "Computer Science",
  "duration_year": 3,
  "pre_reqs": "Mathematics A-Level",
  "program_id": 1
}
```

#### Update Course
- **URL**: `PUT /api/v1/courses/{course_id}`
- **Description**: Update course information
- **Authentication**: Required

**Request Body:** (Same as Create Course)

**Response (200):**
```json
{
  "id": 1,
  "course_name": "Computer Science with AI",
  "duration_year": 4,
  "pre_reqs": "Mathematics A-Level, Physics A-Level",
  "program_id": 1
}
```

#### Delete Course
- **URL**: `DELETE /api/v1/courses/{course_id}`
- **Description**: Delete a course record
- **Authentication**: Required

**Response (200):**
```json
{
  "message": "Course deleted successfully"
}
```

---

### 5. Additional Endpoints

The following endpoints follow the same CRUD pattern as above:

#### Academic Records
- `POST /api/v1/academic-records/` - Create academic record
- `GET /api/v1/academic-records/` - Get all academic records
- `GET /api/v1/academic-records/{id}` - Get specific academic record
- `PUT /api/v1/academic-records/{id}` - Update academic record
- `DELETE /api/v1/academic-records/{id}` - Delete academic record

#### English Tests
- `POST /api/v1/english-tests/` - Create English test record
- `GET /api/v1/english-tests/` - Get all English test records
- `GET /api/v1/english-tests/{id}` - Get specific English test record
- `PUT /api/v1/english-tests/{id}` - Update English test record
- `DELETE /api/v1/english-tests/{id}` - Delete English test record

#### Work Experiences
- `POST /api/v1/work-experiences/` - Create work experience record
- `GET /api/v1/work-experiences/` - Get all work experience records
- `GET /api/v1/work-experiences/{id}` - Get specific work experience record
- `PUT /api/v1/work-experiences/{id}` - Update work experience record
- `DELETE /api/v1/work-experiences/{id}` - Delete work experience record

#### Documents
- `POST /api/v1/documents/` - Create document record
- `GET /api/v1/documents/` - Get all document records
- `GET /api/v1/documents/{id}` - Get specific document record
- `PUT /api/v1/documents/{id}` - Update document record
- `DELETE /api/v1/documents/{id}` - Delete document record

#### Passport Details
- `POST /api/v1/passport-details/` - Create passport details record
- `GET /api/v1/passport-details/` - Get all passport details records
- `GET /api/v1/passport-details/{id}` - Get specific passport details record
- `PUT /api/v1/passport-details/{id}` - Update passport details record
- `DELETE /api/v1/passport-details/{id}` - Delete passport details record

#### Student Preferences
- `POST /api/v1/student-preferences/` - Create student preference record
- `GET /api/v1/student-preferences/` - Get all student preference records
- `GET /api/v1/student-preferences/{id}` - Get specific student preference record
- `PUT /api/v1/student-preferences/{id}` - Update student preference record
- `DELETE /api/v1/student-preferences/{id}` - Delete student preference record

#### Emergency Contacts
- `POST /api/v1/emergency-contacts/` - Create emergency contact record
- `GET /api/v1/emergency-contacts/` - Get all emergency contact records
- `GET /api/v1/emergency-contacts/{id}` - Get specific emergency contact record
- `PUT /api/v1/emergency-contacts/{id}` - Update emergency contact record
- `DELETE /api/v1/emergency-contacts/{id}` - Delete emergency contact record

#### Addresses
- `POST /api/v1/addresses/` - Create address record
- `GET /api/v1/addresses/` - Get all address records
- `GET /api/v1/addresses/{id}` - Get specific address record
- `PUT /api/v1/addresses/{id}` - Update address record
- `DELETE /api/v1/addresses/{id}` - Delete address record

#### Lead Details
- `POST /api/v1/lead-details/` - Create lead details record
- `GET /api/v1/lead-details/` - Get all lead details records
- `GET /api/v1/lead-details/{id}` - Get specific lead details record
- `PUT /api/v1/lead-details/{id}` - Update lead details record
- `DELETE /api/v1/lead-details/{id}` - Delete lead details record

#### Background Checks
- `POST /api/v1/background-checks/` - Create background check record
- `GET /api/v1/background-checks/` - Get all background check records
- `GET /api/v1/background-checks/{id}` - Get specific background check record
- `PUT /api/v1/background-checks/{id}` - Update background check record
- `DELETE /api/v1/background-checks/{id}` - Delete background check record

#### Campuses
- `POST /api/v1/campuses/` - Create campus record
- `GET /api/v1/campuses/` - Get all campus records
- `GET /api/v1/campuses/{id}` - Get specific campus record
- `PUT /api/v1/campuses/{id}` - Update campus record
- `DELETE /api/v1/campuses/{id}` - Delete campus record

#### Deposits
- `POST /api/v1/deposits/` - Create deposit record
- `GET /api/v1/deposits/` - Get all deposit records
- `GET /api/v1/deposits/{id}` - Get specific deposit record
- `PUT /api/v1/deposits/{id}` - Update deposit record
- `DELETE /api/v1/deposits/{id}` - Delete deposit record

#### Payment Plans
- `POST /api/v1/payment-plans/` - Create payment plan record
- `GET /api/v1/payment-plans/` - Get all payment plan records
- `GET /api/v1/payment-plans/{id}` - Get specific payment plan record
- `PUT /api/v1/payment-plans/{id}` - Update payment plan record
- `DELETE /api/v1/payment-plans/{id}` - Delete payment plan record

#### Programs
- `POST /api/v1/programs/` - Create program record
- `GET /api/v1/programs/` - Get all program records
- `GET /api/v1/programs/{id}` - Get specific program record
- `PUT /api/v1/programs/{id}` - Update program record
- `DELETE /api/v1/programs/{id}` - Delete program record

#### Intakes
- `POST /api/v1/intakes/` - Create intake record
- `GET /api/v1/intakes/` - Get all intake records
- `GET /api/v1/intakes/{id}` - Get specific intake record
- `PUT /api/v1/intakes/{id}` - Update intake record
- `DELETE /api/v1/intakes/{id}` - Delete intake record

#### Scholarships
- `POST /api/v1/scholarships/` - Create scholarship record
- `GET /api/v1/scholarships/` - Get all scholarship records
- `GET /api/v1/scholarships/{id}` - Get specific scholarship record
- `PUT /api/v1/scholarships/{id}` - Update scholarship record
- `DELETE /api/v1/scholarships/{id}` - Delete scholarship record

#### Qualification Requirements
- `POST /api/v1/qualification-requirements/` - Create qualification requirement record
- `GET /api/v1/qualification-requirements/` - Get all qualification requirement records
- `GET /api/v1/qualification-requirements/{id}` - Get specific qualification requirement record
- `PUT /api/v1/qualification-requirements/{id}` - Update qualification requirement record
- `DELETE /api/v1/qualification-requirements/{id}` - Delete qualification requirement record

#### Assessment Modes
- `POST /api/v1/assessment-modes/` - Create assessment mode record
- `GET /api/v1/assessment-modes/` - Get all assessment mode records
- `GET /api/v1/assessment-modes/{id}` - Get specific assessment mode record
- `PUT /api/v1/assessment-modes/{id}` - Update assessment mode record
- `DELETE /api/v1/assessment-modes/{id}` - Delete assessment mode record

#### Language Tests
- `POST /api/v1/language-tests/` - Create language test record
- `GET /api/v1/language-tests/` - Get all language test records
- `GET /api/v1/language-tests/{id}` - Get specific language test record
- `PUT /api/v1/language-tests/{id}` - Update language test record
- `DELETE /api/v1/language-tests/{id}` - Delete language test record

#### Language Requirements
- `POST /api/v1/language-requirements/` - Create language requirement record
- `GET /api/v1/language-requirements/` - Get all language requirement records
- `GET /api/v1/language-requirements/{id}` - Get specific language requirement record
- `PUT /api/v1/language-requirements/{id}` - Update language requirement record
- `DELETE /api/v1/language-requirements/{id}` - Delete language requirement record

#### Language Waivers
- `POST /api/v1/language-waivers/` - Create language waiver record
- `GET /api/v1/language-waivers/` - Get all language waiver records
- `GET /api/v1/language-waivers/{id}` - Get specific language waiver record
- `PUT /api/v1/language-waivers/{id}` - Update language waiver record
- `DELETE /api/v1/language-waivers/{id}` - Delete language waiver record

#### Course Search Logs
- `POST /api/v1/course-search-logs/` - Create course search log record
- `GET /api/v1/course-search-logs/` - Get all course search log records
- `GET /api/v1/course-search-logs/{id}` - Get specific course search log record
- `PUT /api/v1/course-search-logs/{id}` - Update course search log record
- `DELETE /api/v1/course-search-logs/{id}` - Delete course search log record

#### Consultants
- `POST /api/v1/consultants/` - Create consultant record
- `GET /api/v1/consultants/` - Get all consultant records
- `GET /api/v1/consultants/{id}` - Get specific consultant record
- `PUT /api/v1/consultants/{id}` - Update consultant record
- `DELETE /api/v1/consultants/{id}` - Delete consultant record

#### Admins
- `POST /api/v1/admins/` - Create admin record
- `GET /api/v1/admins/` - Get all admin records
- `GET /api/v1/admins/{id}` - Get specific admin record
- `PUT /api/v1/admins/{id}` - Update admin record
- `DELETE /api/v1/admins/{id}` - Delete admin record

---

## Error Responses

### Common HTTP Status Codes

**400 Bad Request**
```json
{
  "detail": "Validation error message"
}
```

**401 Unauthorized**
```json
{
  "detail": "Invalid token"
}
```

**404 Not Found**
```json
{
  "detail": "Resource not found"
}
```

**422 Unprocessable Entity**
```json
{
  "detail": [
    {
      "loc": ["body", "field_name"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Frontend Integration Examples

### JavaScript/TypeScript Examples

#### Authentication Flow
```javascript
// Register user
const registerUser = async (userData) => {
  const response = await fetch('http://localhost:8000/api/v1/users/register', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(userData)
  });
  return response.json();
};

// Login user
const loginUser = async (credentials) => {
  const formData = new FormData();
  formData.append('username', credentials.username);
  formData.append('password', credentials.password);
  
  const response = await fetch('http://localhost:8000/api/v1/users/login', {
    method: 'POST',
    body: formData
  });
  return response.json();
};

// Get current user
const getCurrentUser = async (token) => {
  const response = await fetch('http://localhost:8000/api/v1/users/me', {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  });
  return response.json();
};
```

#### CRUD Operations
```javascript
// Create student
const createStudent = async (studentData, token) => {
  const response = await fetch('http://localhost:8000/api/v1/students/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(studentData)
  });
  return response.json();
};

// Get all students
const getStudents = async (token, skip = 0, limit = 100) => {
  const response = await fetch(`http://localhost:8000/api/v1/students/?skip=${skip}&limit=${limit}`, {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  });
  return response.json();
};

// Update student
const updateStudent = async (studentId, studentData, token) => {
  const response = await fetch(`http://localhost:8000/api/v1/students/${studentId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify(studentData)
  });
  return response.json();
};

// Delete student
const deleteStudent = async (studentId, token) => {
  const response = await fetch(`http://localhost:8000/api/v1/students/${studentId}`, {
    method: 'DELETE',
    headers: {
      'Authorization': `Bearer ${token}`
    }
  });
  return response.json();
};
```

### React Hook Example
```javascript
import { useState, useEffect } from 'react';

const useStudents = (token) => {
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const fetchStudents = async () => {
    try {
      setLoading(true);
      const response = await fetch('http://localhost:8000/api/v1/students/', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      if (!response.ok) {
        throw new Error('Failed to fetch students');
      }
      
      const data = await response.json();
      setStudents(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (token) {
      fetchStudents();
    }
  }, [token]);

  return { students, loading, error, refetch: fetchStudents };
};
```

---

## Data Validation Rules

### User Fields
- `username`: 3-50 characters, alphanumeric
- `password`: 6-128 characters
- `user_type`: string (e.g., "student", "admin", "consultant")

### Student Fields
- `given_name`: Required, minimum 1 character
- `last_name`: Required, minimum 1 character
- `mobile_number`: Required, minimum 7 characters
- `email`: Valid email format
- `gender`: Optional string
- `date_of_birth`: Optional date (YYYY-MM-DD format)
- `marital_status`: Optional string
- `nationality`: Optional string
- `place_of_birth`: Optional string
- `highest_qualification`: Optional string
- `study_gap_years`: Optional float
- `total_years_of_education`: Optional float
- `has_work_experience`: Optional boolean
- `personal_notes`: Optional string

### University Fields
- `university_name`: Optional string
- `no_of_campuses`: Optional integer
- `ranking_uk`: Optional integer
- `ranking_global`: Optional integer

### Course Fields
- `course_name`: Optional string
- `duration_year`: Optional integer
- `pre_reqs`: Optional string
- `program_id`: Required integer (foreign key)

---

## Testing the API

You can test the API using tools like:
- **Postman**
- **cURL**
- **FastAPI's automatic interactive docs** at `http://localhost:8000/docs`

### Example cURL Commands

```bash
# Register a user
curl -X POST "http://localhost:8000/api/v1/users/register" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "password123", "user_type": "student"}'

# Login
curl -X POST "http://localhost:8000/api/v1/users/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=password123"

# Get students (with token)
curl -X GET "http://localhost:8000/api/v1/students/" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

This documentation provides a complete reference for frontend developers to integrate with your StudyPrime API. All endpoints follow RESTful conventions and use standard HTTP methods and status codes. 