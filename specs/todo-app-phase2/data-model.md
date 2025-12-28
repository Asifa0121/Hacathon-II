# Data Model: Todo App Phase II

## User Entity

**Definition**: Represents an authenticated user in the system

**Fields**:
- `id`: int (unique identifier, auto-assigned, primary key)
- `email`: str (required, unique, valid email format)
- `password_hash`: str (required, securely hashed password)
- `created_at`: datetime (timestamp of account creation)
- `updated_at`: datetime (timestamp of last update)

**Validation Rules**:
- `email` must be unique across all users
- `email` must follow valid email format
- `password_hash` must be securely hashed (not plain text)
- `created_at` set automatically on creation
- `updated_at` updated automatically on changes

## Task Entity

**Definition**: Represents a single todo item that belongs to a specific user

**Fields**:
- `id`: int (unique identifier, auto-assigned, primary key)
- `user_id`: int (foreign key to User, required)
- `title`: str (required, non-empty)
- `description`: str (optional, can be empty)
- `completed`: bool (default: False)
- `created_at`: datetime (timestamp of task creation)
- `updated_at`: datetime (timestamp of last update)

**Validation Rules**:
- `id` must be unique within the application
- `user_id` must reference an existing User
- `title` must be provided and not empty/whitespace-only
- `completed` is boolean (True=complete, False=incomplete)
- `created_at` set automatically on creation
- `updated_at` updated automatically on changes

**Relationships**:
- `user_id` is a foreign key to the User entity
- One User can have many Tasks (1:N relationship)

**State Transitions**:
- New task: `completed = False` (default)
- Toggle operation: `completed = not completed`

## Database Schema

**Tables**:
- `users`: Stores user account information
- `tasks`: Stores task information with user foreign key reference

**Constraints**:
- Foreign key constraint between tasks.user_id and users.id
- Unique constraint on users.email
- Not-null constraints on required fields
- Indexes on user_id for efficient task queries by user

## API Access Patterns

**Authentication**:
- User credentials verified against users table
- JWT token issued upon successful authentication

**Task Operations**:
- All task operations filtered by authenticated user's ID
- Database queries include WHERE clause filtering by user_id
- Unauthorized access attempts rejected at application level