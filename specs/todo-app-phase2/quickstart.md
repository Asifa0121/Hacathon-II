# Quickstart: Todo App Phase II

## Prerequisites

- Node.js 18+ for frontend
- Python 3.13+ for backend
- Neon PostgreSQL account and database
- Git for version control

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Backend Setup
```bash
# Navigate to backend directory
cd backend/

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your database connection details
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend/

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local with your API endpoints and auth settings
```

### 4. Database Setup
```bash
# From backend directory
cd backend/

# Run database migrations (if applicable)
python -c "from database import engine, Base; Base.metadata.create_all(engine)"
```

## Running the Application

### Backend (API Server)
```bash
cd backend/
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload --port 8000
```

### Frontend (Development Server)
```bash
cd frontend/
npm run dev
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Backend docs: http://localhost:8000/docs

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://username:password@localhost:5432/todo_app
JWT_SECRET=your-super-secret-jwt-key
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_AUTH_URL=http://localhost:8000/auth
```

## Basic Usage

### User Registration
1. Navigate to http://localhost:3000/signup
2. Enter your email and password
3. Account will be created and you'll be logged in

### User Login
1. Navigate to http://localhost:3000/signin
2. Enter your credentials
3. JWT token will be stored and used for API requests

### Managing Tasks
1. After login, you'll be redirected to the dashboard
2. Use the interface to add, view, update, and delete tasks
3. Tasks are automatically filtered by your user ID
4. Toggle completion status with the checkbox

## API Endpoints

### Authentication
- POST /auth/signup - Create new user account
- POST /auth/signin - Authenticate user and return JWT

### Tasks (require authentication)
- GET /api/{user_id}/tasks - Get all tasks for user
- POST /api/{user_id}/tasks - Create new task for user
- PUT /api/{user_id}/tasks/{id} - Update task for user
- DELETE /api/{user_id}/tasks/{id} - Delete task for user
- PATCH /api/{user_id}/tasks/{id}/complete - Toggle task completion

## Error Handling

The application returns appropriate HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request (validation error)
- 401: Unauthorized (invalid JWT)
- 403: Forbidden (attempting to access another user's data)
- 404: Not Found (resource doesn't exist)
- 500: Internal Server Error