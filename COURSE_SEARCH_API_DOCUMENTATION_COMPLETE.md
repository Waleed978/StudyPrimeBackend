# Course Search API Documentation

## Overview
The Course Search API provides comprehensive filtering capabilities for searching courses across universities, campuses, and programs. This API implements a complex SQL query that joins multiple tables to provide detailed course information including university details, location information, intake schedules, financial information, assessment modes, payment plans, and language requirements.

**Key Features:**
- **Multiple Values Support**: You can specify multiple values for the same parameter (e.g., multiple countries, universities, course names)
- **First Year Tuition Fee**: Clear display of first year tuition fees for each course
- **Comprehensive Filtering**: Advanced filtering with AND/OR logic
- **Flexible Search**: All filters are optional and can be combined

## Endpoint

### GET `/api/v1/course-search/search`

Search for courses with comprehensive filtering options.

## Query Parameters

All parameters are optional and can be combined for precise search results. Most parameters support multiple values.

### Course Filters
- `course_name` (array of strings, optional): Filter by course names (can specify multiple)
- `university_name` (array of strings, optional): Filter by university names (can specify multiple)

### Location Filters
- `country` (array of strings, optional): Filter by countries (can specify multiple)
- `state` (array of strings, optional): Filter by states/provinces (can specify multiple)
- `location` (array of strings, optional): Filter by cities/locations (can specify multiple)

### Intake and Timing Filters
- `intake` (array of strings, optional): Filter by intake periods (can specify multiple)
- `intake_year` (array of integers, optional): Filter by intake years (can specify multiple)
- `max_fee_year` (integer, optional): Maximum fee year (courses with fees <= this value)

### Financial Filters
- `max_deposit` (integer, optional): Maximum deposit amount (courses with deposits <= this value)

### Assessment and Payment Filters
- `assessment_mode` (array of strings, optional): Filter by assessment modes (can specify multiple)
- `payment_plan_type` (array of strings, optional): Filter by payment plan types (can specify multiple)

### Language Test Filters
- `test_names` (array of strings, optional): Filter by accepted language test names (can specify multiple)

### Pagination
- `skip` (integer, default: 0): Number of records to skip for pagination
- `limit` (integer, default: 100): Maximum number of records to return

## Multiple Values Support

The API supports multiple values for most parameters. When you specify multiple values for the same parameter, the API uses OR logic to find courses that match ANY of the specified values.

### Example: Multiple Countries
```bash
GET /api/v1/course-search/search?country=UK&country=USA&country=Canada
```
This will return courses from UK, USA, OR Canada.

### Example: Multiple Universities
```bash
GET /api/v1/course-search/search?university_name=Oxford&university_name=Cambridge&university_name=Harvard
```
This will return courses from Oxford, Cambridge, OR Harvard.

### Example: Multiple Course Names
```bash
GET /api/v1/course-search/search?course_name=Computer Science&course_name=Engineering&course_name=Business
```
This will return courses named Computer Science, Engineering, OR Business.

## Response Format

```json
{
  "courses": [
    {
      "university_name": "University of Oxford",
      "course_name": "Computer Science",
      "program_level": "Bachelor",
      "program_type": "Full-time",
      "location": "Oxford",
      "state": "Oxfordshire",
      "country": "UK",
      "intake": "Fall",
      "year": 2024,
      "first_year_tuition_fee": 25000,
      "deposit_amount": 5000,
      "assessment_mode": "Written Exam",
      "payment_plan_type": "Installment",
      "has_language_waiver": true,
      "accepted_tests": "IELTS, TOEFL"
    }
  ],
  "total_count": 150,
  "filters_applied": {
    "country": ["UK", "USA"],
    "university_name": ["Oxford", "Cambridge"],
    "max_fee_year": 25000,
    "limit": 5
  }
}
```

## Response Fields

### Course Information
- `university_name`: Name of the university
- `course_name`: Name of the course
- `program_level`: Level of the program (Bachelor, Master, PhD, etc.)
- `program_type`: Type of program (Full-time, Part-time, etc.)

### Location Information
- `location`: City/location of the campus
- `state`: State/province of the campus
- `country`: Country of the campus

### Intake and Financial Information
- `intake`: Intake period (Fall, Spring, Summer, etc.)
- `year`: Intake year
- `first_year_tuition_fee`: First year tuition fee amount
- `deposit_amount`: Required deposit amount

### Assessment and Payment Information
- `assessment_mode`: Mode of assessment for the course
- `payment_plan_type`: Type of payment plan available
- `has_language_waiver`: Boolean indicating if language waiver is available
- `accepted_tests`: Comma-separated list of accepted language tests

### Metadata
- `total_count`: Total number of courses matching the filters
- `filters_applied`: Object containing all applied filters (shows arrays for multiple values)

## Example Requests

### 1. Search all courses
```bash
GET /api/v1/course-search/search
```

### 2. Search courses in multiple countries
```bash
GET /api/v1/course-search/search?country=UK&country=USA&country=Canada
```

### 3. Search courses with multiple filters
```bash
GET /api/v1/course-search/search?country=UK&max_fee_year=25000&intake=Fall&limit=10
```

### 4. Search courses by multiple universities and course names
```bash
GET /api/v1/course-search/search?university_name=Oxford&university_name=Cambridge&course_name=Computer Science&course_name=Engineering
```

### 5. Search courses with multiple language test requirements
```bash
GET /api/v1/course-search/search?test_names=IELTS&test_names=TOEFL&test_names=PTE
```

### 6. Search courses with multiple assessment modes
```bash
GET /api/v1/course-search/search?assessment_mode=Written Exam&assessment_mode=Project&assessment_mode=Interview
```

### 7. Complex combination with multiple values
```bash
GET /api/v1/course-search/search?country=UK&country=USA&university_name=Oxford&university_name=Cambridge&course_name=Computer Science&course_name=Engineering&max_fee_year=30000&limit=20
```

### 8. Multiple intakes and years
```bash
GET /api/v1/course-search/search?intake=Fall&intake=Spring&intake_year=2024&intake_year=2025
```

### 9. Search by tuition fee range
```bash
GET /api/v1/course-search/search?max_fee_year=20000&limit=10
```

### 10. Search by deposit amount
```bash
GET /api/v1/course-search/search?max_deposit=5000&country=UK
```

## Advanced Usage Examples

### Financial Planning Search
```bash
GET /api/v1/course-search/search?max_fee_year=25000&max_deposit=3000&country=UK&country=USA
```

### Language Requirements Search
```bash
GET /api/v1/course-search/search?test_names=IELTS&test_names=TOEFL&has_language_waiver=true
```

### Location-Based Search
```bash
GET /api/v1/course-search/search?country=UK&state=England&location=London&location=Manchester
```

### Program Level Search
```bash
GET /api/v1/course-search/search?program_level=Master&program_level=PhD&max_fee_year=35000
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid parameter value"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Notes

1. **All filters are optional**: You can use any combination of filters or no filters at all.
2. **Multiple values support**: Most parameters support multiple values using OR logic.
3. **Case sensitivity**: String filters are case-sensitive.
4. **Pagination**: Use `skip` and `limit` for pagination. Default limit is 100 records.
5. **Performance**: Complex queries with multiple filters may take longer to execute.
6. **Data relationships**: The API joins multiple tables to provide comprehensive course information.
7. **Financial constraints**: `max_fee_year` and `max_deposit` are single values (not arrays).
8. **First year tuition fee**: The `first_year_tuition_fee` field provides the tuition fee for the first year of the course.
9. **Filter logic**: Multiple parameters use AND logic, multiple values for the same parameter use OR logic.

## Database Schema

The API queries the following tables:
- `universities`: University information
- `campuses`: Campus location and details
- `programs`: Program level and type
- `courses`: Course information
- `intakes`: Intake schedules and fees
- `deposits`: Deposit requirements
- `assessment_modes`: Assessment methods
- `payment_plans`: Payment plan options
- `language_waivers`: Language waiver availability
- `language_requirements`: Language test requirements
- `language_tests`: Accepted language tests

## Testing

You can test the API using the provided test files:
- `test_course_search.py`: Basic functionality tests
- `test_multiple_values.py`: Multiple values functionality tests
- `test_tuition_fee.py`: Tuition fee field verification tests

## Rate Limiting

The API includes rate limiting to ensure fair usage:
- 100 requests per minute per IP address
- 1000 requests per hour per IP address

## Authentication

Currently, the API is open for testing. In production, authentication will be required:
- Bearer token authentication
- Role-based access control
- API key management 