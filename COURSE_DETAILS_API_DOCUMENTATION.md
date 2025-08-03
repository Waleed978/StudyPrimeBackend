# Course Details API Documentation

## Overview
The Course Details API provides detailed information about specific courses and their intakes. This API allows you to get comprehensive course information including university details, financial information, language requirements, and more for multiple course-intake combinations.

## Base URL
```
http://localhost:8000/api/v1/course-details
```

## Authentication
All endpoints require authentication. Include the authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Endpoints

### 1. Get Course Details
**POST** `/api/v1/course-details/`

Retrieves detailed course information for multiple course-intake combinations.

#### Request Body
```json
{
  "course_intake_combinations": [
    {
      "course_id": 1,
      "intake_id": 3
    },
    {
      "course_id": 5,
      "intake_id": 2
    },
    {
      "course_id": 8,
      "intake_id": 4
    }
  ]
}
```

#### Request Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `course_intake_combinations` | array | Yes | Array of course-intake combinations |
| `course_id` | integer | Yes | ID of the course |
| `intake_id` | integer | Yes | ID of the intake period |

#### Response (200 OK)
```json
[
  {
    "course_id": 1,
    "intake_id": 3,
    "university_name": "Bangor University",
    "course_name": "MSc Public Health and Health Promotion",
    "location": "Bangor, Gwynedd, Wales, England",
    "state": "Gwynedd",
    "country": "England",
    "program_level": "Postgraduate",
    "program_type": "Taught",
    "intake": "May",
    "year": 2025,
    "first_year_tuition_fee": 18000.0,
    "deposit_amount": 50.0,
    "assessment_mode": "N/A",
    "payment_plan_type": "Installments",
    "has_language_waiver": true,
    "accepted_tests": "Duolingo, IELTS, LanguageCert Academic, PTE, TOEFL iBT",
    "is_verified": true,
    "tags": ["Affordable Option", "Quick Admit Response", "High Admit Rate"]
  },
  {
    "course_id": 5,
    "intake_id": 2,
    "university_name": "University of Manchester",
    "course_name": "MSc Computer Science",
    "location": "Manchester, England",
    "state": null,
    "country": "England",
    "program_level": "Postgraduate",
    "program_type": "Taught",
    "intake": "September",
    "year": 2025,
    "first_year_tuition_fee": 25000.0,
    "deposit_amount": 2000.0,
    "assessment_mode": "Exams and Coursework",
    "payment_plan_type": "Full Payment",
    "has_language_waiver": false,
    "accepted_tests": "IELTS, TOEFL iBT",
    "is_verified": true,
    "tags": ["High Admit Rate"]
  }
]
```

#### Response Fields
| Field | Type | Description |
|-------|------|-------------|
| `course_id` | integer | Unique identifier for the course |
| `intake_id` | integer | Unique identifier for the intake |
| `university_name` | string | Name of the university |
| `course_name` | string | Name of the course |
| `location` | string | Full location string |
| `state` | string | State/region (optional) |
| `country` | string | Country name |
| `program_level` | string | Level of the program (e.g., "Postgraduate") |
| `program_type` | string | Type of program (e.g., "Taught") |
| `intake` | string | Intake period (e.g., "May", "September") |
| `year` | integer | Year of the intake |
| `first_year_tuition_fee` | float | Tuition fee for the first year |
| `deposit_amount` | float | Required deposit amount |
| `assessment_mode` | string | Mode of assessment |
| `payment_plan_type` | string | Type of payment plan |
| `has_language_waiver` | boolean | Whether language waiver is available |
| `accepted_tests` | string | Comma-separated list of accepted language tests |
| `is_verified` | boolean | Whether the course is verified |
| `tags` | array | Array of tags (e.g., "Affordable Option", "Quick Admit Response") |

#### Error Responses
- **400 Bad Request**: Invalid request data
- **401 Unauthorized**: Missing or invalid authentication token
- **422 Unprocessable Entity**: Validation errors in request body

---

## Data Models

### CourseIntakeCombination
```json
{
  "course_id": "integer (required)",
  "intake_id": "integer (required)"
}
```

### CourseDetailsRequest
```json
{
  "course_intake_combinations": "array of CourseIntakeCombination (required)"
}
```

### CourseDetailsResponse
```json
{
  "course_id": "integer",
  "intake_id": "integer",
  "university_name": "string",
  "course_name": "string",
  "location": "string",
  "state": "string (optional)",
  "country": "string",
  "program_level": "string",
  "program_type": "string",
  "intake": "string",
  "year": "integer",
  "first_year_tuition_fee": "float",
  "deposit_amount": "float (optional)",
  "assessment_mode": "string (optional)",
  "payment_plan_type": "string (optional)",
  "has_language_waiver": "boolean",
  "accepted_tests": "string (optional)",
  "is_verified": "boolean",
  "tags": "array of strings"
}
```

---

## Usage Examples

### Frontend Integration Examples

#### 1. Get Course Details for Multiple Combinations (JavaScript)
```javascript
const getCourseDetails = async (courseIntakeCombinations) => {
  try {
    const response = await fetch('/api/v1/course-details/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        course_intake_combinations: courseIntakeCombinations
      })
    });
    
    if (response.ok) {
      const courseDetails = await response.json();
      return courseDetails;
    }
  } catch (error) {
    console.error('Error fetching course details:', error);
  }
};

// Example usage
const combinations = [
  { course_id: 1, intake_id: 3 },
  { course_id: 5, intake_id: 2 },
  { course_id: 8, intake_id: 4 }
];

const details = await getCourseDetails(combinations);
```

#### 2. Get Course Details for Single Combination (JavaScript)
```javascript
const getSingleCourseDetails = async (courseId, intakeId) => {
  try {
    const response = await fetch('/api/v1/course-details/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({
        course_intake_combinations: [
          { course_id: courseId, intake_id: intakeId }
        ]
      })
    });
    
    if (response.ok) {
      const courseDetails = await response.json();
      return courseDetails[0]; // Return first (and only) result
    }
  } catch (error) {
    console.error('Error fetching course details:', error);
  }
};
```

#### 3. Display Course Information (JavaScript)
```javascript
const displayCourseInfo = (courseDetail) => {
  const courseInfo = {
    title: courseDetail.course_name,
    university: courseDetail.university_name,
    location: courseDetail.location,
    tuitionFee: `GBP ${courseDetail.first_year_tuition_fee}`,
    deposit: `GBP ${courseDetail.deposit_amount}`,
    intake: `${courseDetail.intake} ${courseDetail.year}`,
    languageWaiver: courseDetail.has_language_waiver ? "Available" : "Not Available",
    acceptedTests: courseDetail.accepted_tests?.split(', ') || [],
    tags: courseDetail.tags
  };
  
  // Update UI with course information
  updateCourseDisplay(courseInfo);
};
```

---

## Features

### ✅ Complete Course Information
- University and course details
- Location and campus information
- Financial information (tuition, deposit)
- Assessment and payment details
- Language requirements and waivers

### ✅ Multiple Course Support
- Get details for multiple course-intake combinations in one request
- Efficient batch processing
- Unique results for each combination

### ✅ Smart Tagging System
- **Affordable Option**: Courses with tuition < £20,000
- **Quick Admit Response**: Courses with deposit < £100
- **High Admit Rate**: Courses with language waiver available

### ✅ Verified Status
- All courses are marked as verified by default
- Ensures data reliability

---

## Error Handling

### Common Error Codes
- **400 Bad Request**: Invalid request format or missing required fields
- **401 Unauthorized**: Missing or invalid authentication token
- **422 Unprocessable Entity**: Validation errors in request body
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
2. **Validation**: Ensure course_id and intake_id combinations exist in database
3. **Batch Processing**: Use multiple combinations for efficiency
4. **Error Handling**: Implement proper error handling for all API calls
5. **Data Integrity**: Verify course-intake combinations before sending

---

## Rate Limiting
- Standard rate limiting applies
- Recommended: Maximum 100 requests per minute per user

---

## Support
For technical support or questions about this API, please contact the development team. 