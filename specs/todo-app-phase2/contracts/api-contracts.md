# API Contracts: Todo App Phase II

## Authentication Endpoints

### POST /auth/signup
**Description**: Create a new user account
**Request Body**:
```json
{
  "email": "string (required, valid email format)",
  "password": "string (required, minimum 8 characters)"
}
```
**Response (201 Created)**:
```json
{
  "user_id": "integer",
  "email": "string",
  "token": "JWT string"
}
```
**Errors**:
- 400: Invalid email format or weak password
- 409: Email already exists

### POST /auth/signin
**Description**: Authenticate user and return JWT token
**Request Body**:
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```
**Response (200 OK)**:
```json
{
  "user_id": "integer",
  "email": "string",
  "token": "JWT string"
}
```
**Errors**:
- 401: Invalid credentials

## Task Management Endpoints (require authentication)

### GET /api/tasks
**Description**: Get all tasks for the authenticated user
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
**Response (200 OK)**:
```json
[
  {
    "id": "integer",
    "user_id": "integer",
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "created_at": "ISO 8601 datetime string",
    "updated_at": "ISO 8601 datetime string"
  }
]
```
**Errors**:
- 401: Invalid or missing JWT token

### POST /api/tasks
**Description**: Create a new task for the authenticated user
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
**Request Body**:
```json
{
  "title": "string (required, non-empty)",
  "description": "string (optional)",
  "completed": "boolean (optional, default: false)"
}
```
**Response (201 Created)**:
```json
{
  "id": "integer",
  "user_id": "integer",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```
**Errors**:
- 400: Invalid request body
- 401: Invalid or missing JWT token

### PUT /api/tasks/{id}
**Description**: Update an existing task for the authenticated user
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
**Path Parameter**:
- id: integer (task ID)
**Request Body**:
```json
{
  "title": "string (optional)",
  "description": "string (optional)",
  "completed": "boolean (optional)"
}
```
**Response (200 OK)**:
```json
{
  "id": "integer",
  "user_id": "integer",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```
**Errors**:
- 400: Invalid request body
- 401: Invalid or missing JWT token
- 403: Task doesn't belong to user
- 404: Task not found

### DELETE /api/tasks/{id}
**Description**: Delete a task for the authenticated user
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
**Path Parameter**:
- id: integer (task ID)
**Response (204 No Content)**:
- No response body

**Errors**:
- 401: Invalid or missing JWT token
- 403: Task doesn't belong to user
- 404: Task not found

### PATCH /api/tasks/{id}/complete
**Description**: Toggle the completion status of a task for the authenticated user
**Headers**:
- Authorization: Bearer {JWT_TOKEN}
**Path Parameter**:
- id: integer (task ID)
**Request Body**:
```json
{
  "completed": "boolean (optional, will toggle if not provided)"
}
```
**Response (200 OK)**:
```json
{
  "id": "integer",
  "user_id": "integer",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "created_at": "ISO 8601 datetime string",
  "updated_at": "ISO 8601 datetime string"
}
```
**Errors**:
- 401: Invalid or missing JWT token
- 403: Task doesn't belong to user
- 404: Task not found