# Consultants API Documentation

This document provides comprehensive documentation for the Consultants API endpoints, which manage consultant data and their relationships with users.

## Table Structure

The `consultants` table has the following structure:
```sql
CREATE TABLE consultants (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL UNIQUE,
    full_name VARCHAR NOT NULL,
    email VARCHAR NOT NULL UNIQUE,
    phone VARCHAR,
    department VARCHAR,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## API Endpoints

### Base URL
All endpoints are prefixed with `/api/v1/consultants`

### 1. Create Consultant

**Endpoint:** `POST /api/v1/consultants/`

**Description:** Creates a new consultant record.

**Request Body:**
```json
{
    "user_id": 5,
    "full_name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "department": "Admissions"
}
```

**Response:**
```json
{
    "id": 1,
    "user_id": 5,
    "full_name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "department": "Admissions"
}
```

**Status Codes:**
- `201 Created`: Successfully created
- `400 Bad Request`: Invalid data
- `409 Conflict`: Email or user_id already exists

### 2. List All Consultants (Basic)

**Endpoint:** `GET /api/v1/consultants/`

**Description:** Retrieves all consultants with basic information.

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "user_id": 5,
        "full_name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1234567890",
        "department": "Admissions"
    },
    {
        "id": 2,
        "user_id": 6,
        "full_name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "+1234567891",
        "department": "Student Services"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 3. List All Consultants with User Information ⭐

**Endpoint:** `GET /api/v1/consultants/with-user-info`

**Description:** Retrieves all consultants with comprehensive user information including username and user_type.

**Query Parameters:**
- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum number of records to return (default: 100)

**Response:**
```json
[
    {
        "id": 1,
        "user_id": 5,
        "full_name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+1234567890",
        "department": "Admissions",
        "username": "johndoe",
        "user_type": "consultant"
    },
    {
        "id": 2,
        "user_id": 6,
        "full_name": "Jane Smith",
        "email": "jane.smith@example.com",
        "phone": "+1234567891",
        "department": "Student Services",
        "username": "janesmith",
        "user_type": "consultant"
    }
]
```

**Status Codes:**
- `200 OK`: Success

### 4. Get Specific Consultant

**Endpoint:** `GET /api/v1/consultants/{consultant_id}`

**Description:** Retrieves a specific consultant by ID.

**Path Parameters:**
- `consultant_id`: The ID of the consultant

**Response:**
```json
{
    "id": 1,
    "user_id": 5,
    "full_name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "department": "Admissions"
}
```

**Status Codes:**
- `200 OK`: Success
- `404 Not Found`: Consultant not found

### 5. Update Consultant

**Endpoint:** `PUT /api/v1/consultants/{consultant_id}`

**Description:** Updates an existing consultant record.

**Path Parameters:**
- `consultant_id`: The ID of the consultant to update

**Request Body:**
```json
{
    "full_name": "John Doe Updated",
    "email": "john.doe.updated@example.com",
    "phone": "+1234567899",
    "department": "Student Services"
}
```

**Response:**
```json
{
    "id": 1,
    "user_id": 5,
    "full_name": "John Doe Updated",
    "email": "john.doe.updated@example.com",
    "phone": "+1234567899",
    "department": "Student Services"
}
```

**Status Codes:**
- `200 OK`: Successfully updated
- `404 Not Found`: Consultant not found
- `400 Bad Request`: Invalid data

### 6. Delete Consultant

**Endpoint:** `DELETE /api/v1/consultants/{consultant_id}`

**Description:** Deletes a consultant record.

**Path Parameters:**
- `consultant_id`: The ID of the consultant to delete

**Response:**
```json
{
    "ok": true
}
```

**Status Codes:**
- `200 OK`: Successfully deleted
- `404 Not Found`: Consultant not found

## Data Models

### ConsultantBase
```python
class ConsultantBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str]
    department: Optional[str]
```

### ConsultantCreate
```python
class ConsultantCreate(ConsultantBase):
    user_id: int
```

### ConsultantUpdate
```python
class ConsultantUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department: Optional[str] = None
```

### ConsultantRead
```python
class ConsultantRead(ConsultantBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
```

### ConsultantWithUserInfo
```python
class ConsultantWithUserInfo(BaseModel):
    id: int
    user_id: int
    full_name: str
    email: EmailStr
    phone: Optional[str]
    department: Optional[str]
    username: str
    user_type: str
    
    class Config:
        from_attributes = True
```

## Database Constraints

1. **Primary Key:** `id` - Auto-incrementing integer
2. **Foreign Keys:**
   - `user_id` references `users(id)` with CASCADE delete
3. **Unique Constraints:**
   - `user_id` - Each user can only have one consultant record
   - `email` - Email addresses must be unique
4. **Required Fields:**
   - `full_name` - Consultant's full name
   - `email` - Consultant's email address
   - `user_id` - Associated user ID

## Business Rules

1. **One-to-One Relationship:** Each consultant has exactly one user account
2. **User Type Validation:** The associated user must have `user_type = 'consultant'`
3. **Email Uniqueness:** Each consultant must have a unique email address
4. **Cascade Delete:** When a user is deleted, the associated consultant record is automatically deleted
5. **Data Integrity:** All consultant data is linked to a valid user account

## Error Handling

The API includes comprehensive error handling for:
- Invalid data formats
- Missing required fields
- Non-existent records
- Duplicate email addresses
- Duplicate user_id assignments
- Database constraint violations

## Usage Examples

### Get All Consultants with User Information
```bash
curl -X GET "http://localhost:8000/api/v1/consultants/with-user-info"
```

### Get All Consultants (Basic)
```bash
curl -X GET "http://localhost:8000/api/v1/consultants/"
```

### Create a New Consultant
```bash
curl -X POST "http://localhost:8000/api/v1/consultants/" \
     -H "Content-Type: application/json" \
     -d '{
       "user_id": 5,
       "full_name": "John Doe",
       "email": "john.doe@example.com",
       "phone": "+1234567890",
       "department": "Admissions"
     }'
```

### Get Specific Consultant
```bash
curl -X GET "http://localhost:8000/api/v1/consultants/1"
```

### Update Consultant
```bash
curl -X PUT "http://localhost:8000/api/v1/consultants/1" \
     -H "Content-Type: application/json" \
     -d '{
       "full_name": "John Doe Updated",
       "email": "john.doe.updated@example.com",
       "department": "Student Services"
     }'
```

### Delete Consultant
```bash
curl -X DELETE "http://localhost:8000/api/v1/consultants/1"
```

## Key Features

✅ **Comprehensive User Information** - The `/with-user-info` endpoint provides complete consultant data including username and user_type  
✅ **Full CRUD Operations** - Create, Read, Update, Delete consultants  
✅ **Data Integrity** - Foreign key constraints with CASCADE delete  
✅ **Unique Constraints** - Prevents duplicate emails and user assignments  
✅ **RESTful Design** - Follows REST conventions  
✅ **Error Handling** - Proper HTTP status codes and error messages  
✅ **Pagination Support** - For listing endpoints  
✅ **Flexible Updates** - Partial updates supported  

## Notes

- The `/with-user-info` endpoint is the recommended endpoint for getting consultant lists as it provides complete information
- All consultant records must be associated with a valid user account
- Email addresses must be unique across all consultants
- The API supports standard HTTP status codes for proper error handling
- All endpoints follow RESTful conventions 