# Consultant-Filtered Statistics APIs

## Overview
This document provides complete API specifications for the three new consultant-filtered statistics endpoints. These endpoints return the same data structure as the global statistics endpoints, but filtered to only include students assigned to a specific consultant.

## Base URL
```
http://localhost:8000/api/v1/course-search-logs
```

---

## 1. Country-wise Statistics by Consultant

### Endpoint
```
GET /statistics/country-wise/{consultant_id}
```

### Description
Get country-wise statistics for students assigned to a specific consultant. Returns total and successful student counts grouped by country.

### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `consultant_id` | integer | Yes | ID of the consultant to filter by |

### Example Request
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/country-wise/123"
```

### Response Format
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

### Response Fields
| Field | Type | Description |
|-------|------|-------------|
| `country_stats` | array | Array of country statistics |
| `country` | string | Country name |
| `total` | integer | Total number of students (all applications) |
| `successful` | integer | Number of students with successful applications |

### Notes
- Only returns countries where the consultant has assigned students
- Countries are sorted by total count (descending)
- If consultant has no students, returns empty array `[]`

---

## 2. Session-wise Statistics by Consultant

### Endpoint
```
GET /statistics/session-wise/{consultant_id}
```

### Description
Get session-by-session enrollment statistics for students assigned to a specific consultant. Returns enrollment counts grouped by country and session (intake month + year).

### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `consultant_id` | integer | Yes | ID of the consultant to filter by |

### Example Request
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/session-wise/123"
```

### Response Format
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
                },
                {
                    "intake": "May",
                    "year": 2026,
                    "enrollment_count": 5
                }
            ]
        },
        {
            "country": "India",
            "sessions": [
                {
                    "intake": "May",
                    "year": 2025,
                    "enrollment_count": 12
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

### Response Fields
| Field | Type | Description |
|-------|------|-------------|
| `session_statistics` | array | Array of country session statistics |
| `country` | string | Country name |
| `sessions` | array | Array of sessions for this country |
| `intake` | string | Intake month (e.g., "September", "January", "May") |
| `year` | integer | Academic year |
| `enrollment_count` | integer | Number of successful enrollments for this session |

### Notes
- Only returns countries where the consultant has assigned students
- Sessions are sorted by year, then by month within each country
- Includes sessions with 0 enrollments
- Countries are sorted alphabetically

---

## 3. University-wise Statistics by Consultant

### Endpoint
```
GET /statistics/university-wise/{consultant_id}
```

### Description
Get university-wise statistics for students assigned to a specific consultant. Returns total and successful student counts grouped by university.

### Path Parameters
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `consultant_id` | integer | Yes | ID of the consultant to filter by |

### Example Request
```bash
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/university-wise/123"
```

### Response Format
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
        },
        {
            "university": "Stanford",
            "total": 5,
            "successful": 4
        }
    ]
}
```

### Response Fields
| Field | Type | Description |
|-------|------|-------------|
| `university_stats` | array | Array of university statistics |
| `university` | string | University name |
| `total` | integer | Total number of students (all applications) |
| `successful` | integer | Number of students with successful applications |

### Notes
- Only returns universities where the consultant has assigned students
- Universities are sorted by total count (descending)
- Aggregates all campuses of a university together
- If consultant has no students, returns empty array `[]`

---

## Error Responses

### 404 Not Found
```json
{
    "detail": "Consultant not found"
}
```

### 500 Internal Server Error
```json
{
    "detail": "Error retrieving country statistics for consultant 123: [error details]"
}
```

---

## Frontend Implementation Guide

### Key Behavior Notes
1. **Filtered Results**: Only shows data where the consultant has assigned students
2. **Empty Results**: Returns empty arrays if consultant has no students
3. **Same Structure**: Response format identical to global statistics endpoints
4. **Consistent Sorting**: Same sorting logic as global endpoints

### Implementation Tips
- Use the same components as global statistics, just pass the `consultant_id` parameter
- Handle empty results gracefully (show "No data available" message)
- Consider loading states while fetching consultant-specific data
- Cache results if consultant data doesn't change frequently
- Use the same chart components with filtered data

### Use Cases
- **Consultant Dashboard**: Show performance metrics for specific consultant
- **Consultant Reports**: Generate reports for individual consultants
- **Performance Tracking**: Compare consultant success rates across regions/universities
- **Workload Analysis**: Understand consultant's student distribution

### Example Frontend Usage
```javascript
// Fetch country-wise statistics for consultant ID 123
const response = await fetch('/api/v1/course-search-logs/statistics/country-wise/123');
const data = await response.json();

// Use the same chart component as global statistics
<CountryChart data={data.country_stats} title="Consultant Performance by Country" />
```

---

## Data Flow
```
course_search_log → student_consultant (filter by consultant_id) → course → program → campus → university → intake
```

## Success Criteria
- `total`: Count of all students assigned to the consultant
- `successful`: Count of students with `course_status = 'successful'`
- `enrollment_count`: Same as `successful` (for session-wise endpoint)

---

## Testing Examples

### Test with Valid Consultant
```bash
# Test country-wise statistics
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/country-wise/1"

# Test session-wise statistics  
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/session-wise/1"

# Test university-wise statistics
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/university-wise/1"
```

### Test with Non-existent Consultant
```bash
# Should return empty arrays
curl -X GET "http://localhost:8000/api/v1/course-search-logs/statistics/country-wise/99999"
```

---

## Support
For any questions or issues with these APIs, please refer to the main API documentation or contact the backend development team.
