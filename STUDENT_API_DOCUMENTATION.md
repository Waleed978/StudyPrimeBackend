# Student API Documentation

## Base URL
```
http://localhost:8000/api/v1/students
```

## 1. Create Student (Add New Student)

### Endpoint
```
POST /api/v1/students/
```

### Description
Creates a new student record in the system.

### Request Headers
```
Content-Type: application/json
```

### Request Body Schema

| Field | Type | Required | Description | Validation Rules |
|-------|------|----------|-------------|------------------|
| `given_name` | string | ✅ | Student's first/given name | - Minimum 1 character<br>- Strips whitespace |
| `last_name` | string | ✅ | Student's last name | - Minimum 1 character<br>- Strips whitespace |
| `mobile_number` | string | ✅ | Student's mobile phone number | - Minimum 7 characters<br>- Strips whitespace |
| `email` | string | ✅ | Student's email address | - Must be valid email format |
| `gender` | string | ❌ | Student's gender | - Optional field |
| `date_of_birth` | date | ❌ | Student's date of birth | - Format: YYYY-MM-DD |
| `marital_status` | string | ❌ | Student's marital status | - Optional field |
| `nationality` | string | ❌ | Student's nationality | - Optional field |
| `place_of_birth` | string | ❌ | Student's place of birth | - Optional field |
| `highest_qualification` | string | ❌ | Student's highest qualification | - Optional field |
| `study_gap_years` | float | ❌ | Years of gap in studies | - Optional field |
| `total_years_of_education` | float | ❌ | Total years of education | - Optional field |
| `has_work_experience` | boolean | ❌ | Whether student has work experience | - Optional field |
| `personal_notes` | string | ❌ | Additional personal notes | - Optional field |

### Example Request

#### Minimal Required Fields
```json
{
  "given_name": "John",
  "last_name": "Doe",
  "mobile_number": "1234567890",
  "email": "john.doe@example.com"
}
```

#### Complete Request with All Fields
```json
{
  "given_name": "John",
  "last_name": "Doe",
  "mobile_number": "1234567890",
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

### Response

#### Success Response (200 OK)
```json
{
  "id": 1,
  "given_name": "John",
  "last_name": "Doe",
  "mobile_number": "1234567890",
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

#### Error Responses

**422 Unprocessable Entity** - Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "given_name"],
      "msg": "String should have at least 1 character",
      "type": "value_error.any_str.min_length"
    },
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

**500 Internal Server Error**
```json
{
  "detail": "Internal server error"
}
```

---

## 2. Update Student

### Endpoint
```
PUT /api/v1/students/{student_id}
```

### Description
Updates an existing student record by ID.

### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `student_id` | integer | ✅ | The ID of the student to update |

### Request Headers
```
Content-Type: application/json
```

### Request Body Schema
Same as Create Student (all fields are optional for updates)

### Example Request

#### Update Specific Fields
```json
{
  "email": "john.doe.updated@example.com",
  "mobile_number": "9876543210",
  "personal_notes": "Updated notes about the student"
}
```

#### Complete Update
```json
{
  "given_name": "John",
  "last_name": "Smith",
  "mobile_number": "9876543210",
  "email": "john.smith@example.com",
  "gender": "Male",
  "date_of_birth": "1995-05-15",
  "marital_status": "Married",
  "nationality": "Canadian",
  "place_of_birth": "Toronto",
  "highest_qualification": "Master's Degree",
  "study_gap_years": 1.0,
  "total_years_of_education": 18.0,
  "has_work_experience": false,
  "personal_notes": "Updated personal notes"
}
```

### Response

#### Success Response (200 OK)
```json
{
  "id": 1,
  "given_name": "John",
  "last_name": "Smith",
  "mobile_number": "9876543210",
  "email": "john.smith@example.com",
  "gender": "Male",
  "date_of_birth": "1995-05-15",
  "marital_status": "Married",
  "nationality": "Canadian",
  "place_of_birth": "Toronto",
  "highest_qualification": "Master's Degree",
  "study_gap_years": 1.0,
  "total_years_of_education": 18.0,
  "has_work_experience": false,
  "personal_notes": "Updated personal notes"
}
```

#### Error Responses

**404 Not Found** - Student not found
```json
{
  "detail": "Student not found"
}
```

**422 Unprocessable Entity** - Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

**500 Internal Server Error**
```json
{
  "detail": "Internal server error"
}
```

---

## 3. Additional Student Endpoints

### Get Student by ID
```
GET /api/v1/students/{student_id}
```

### List All Students
```
GET /api/v1/students/?skip=0&limit=100
```

### Get Multiple Students by IDs
```
POST /api/v1/students/by-ids
```
Body: `[1, 2, 3]`

### Delete Student
```
DELETE /api/v1/students/{student_id}
```

---

## 4. Common Validation Errors and Solutions

### Email Validation
- **Error**: "value is not a valid email address"
- **Solution**: Ensure email follows standard format (e.g., "user@domain.com")

### String Length Validation
- **Error**: "String should have at least 1 character"
- **Solution**: Ensure required string fields are not empty or only whitespace

### Date Format Validation
- **Error**: "Invalid date format"
- **Solution**: Use ISO date format (YYYY-MM-DD)

### Mobile Number Validation
- **Error**: "String should have at least 7 characters"
- **Solution**: Ensure mobile number has at least 7 digits

---

## 5. Frontend Integration Tips

### JavaScript/TypeScript Example

```javascript
// Create Student
async function createStudent(studentData) {
  try {
    const response = await fetch('/api/v1/students/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(studentData)
    });
    
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(JSON.stringify(errorData.detail));
    }
    
    return await response.json();
  } catch (error) {
    console.error('Error creating student:', error);
    throw error;
  }
}

// Update Student
async function updateStudent(studentId, studentData) {
  try {
    const response = await fetch(`/api/v1/students/${studentId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(studentData)
    });
    
    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(JSON.stringify(errorData.detail));
    }
    
    return await response.json();
  } catch (error) {
    console.error('Error updating student:', error);
    throw error;
  }
}

// Usage Examples
const newStudent = {
  given_name: "Jane",
  last_name: "Doe",
  mobile_number: "1234567890",
  email: "jane.doe@example.com"
};

// Create
createStudent(newStudent)
  .then(student => console.log('Created:', student))
  .catch(error => console.error('Error:', error));

// Update
const updateData = {
  email: "jane.doe.updated@example.com",
  personal_notes: "Updated notes"
};

updateStudent(1, updateData)
  .then(student => console.log('Updated:', student))
  .catch(error => console.error('Error:', error));
```

### React Example

```jsx
import React, { useState } from 'react';

const StudentForm = ({ student, onSubmit, isUpdate = false }) => {
  const [formData, setFormData] = useState(student || {
    given_name: '',
    last_name: '',
    mobile_number: '',
    email: '',
    gender: '',
    date_of_birth: '',
    marital_status: '',
    nationality: '',
    place_of_birth: '',
    highest_qualification: '',
    study_gap_years: '',
    total_years_of_education: '',
    has_work_experience: false,
    personal_notes: ''
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await onSubmit(formData);
    } catch (error) {
      console.error('Form submission error:', error);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder="Given Name *"
        value={formData.given_name}
        onChange={(e) => setFormData({...formData, given_name: e.target.value})}
        required
      />
      <input
        type="text"
        placeholder="Last Name *"
        value={formData.last_name}
        onChange={(e) => setFormData({...formData, last_name: e.target.value})}
        required
      />
      <input
        type="tel"
        placeholder="Mobile Number *"
        value={formData.mobile_number}
        onChange={(e) => setFormData({...formData, mobile_number: e.target.value})}
        required
      />
      <input
        type="email"
        placeholder="Email *"
        value={formData.email}
        onChange={(e) => setFormData({...formData, email: e.target.value})}
        required
      />
      {/* Add other fields as needed */}
      <button type="submit">
        {isUpdate ? 'Update Student' : 'Create Student'}
      </button>
    </form>
  );
};
```

---

## 6. Testing the API

### Using cURL

#### Create Student
```bash
curl -X POST "http://localhost:8000/api/v1/students/" \
  -H "Content-Type: application/json" \
  -d '{
    "given_name": "John",
    "last_name": "Doe",
    "mobile_number": "1234567890",
    "email": "john.doe@example.com"
  }'
```

#### Update Student
```bash
curl -X PUT "http://localhost:8000/api/v1/students/1" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john.doe.updated@example.com",
    "personal_notes": "Updated notes"
  }'
```

### Using Postman
1. Set method to POST or PUT
2. Set URL to `http://localhost:8000/api/v1/students/` (POST) or `http://localhost:8000/api/v1/students/{id}` (PUT)
3. Set Headers: `Content-Type: application/json`
4. Set Body to raw JSON with the required data
