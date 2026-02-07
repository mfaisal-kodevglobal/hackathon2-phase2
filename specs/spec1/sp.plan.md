# Spec 1 Implementation Plan: Backend Core API & Database

## Project: Full-Stack Todo Web Application (Spec 1 - Backend Core API & Database)

### Implementation Strategy:
- Build the backend foundation with FastAPI and SQLModel
- Connect to Neon PostgreSQL database
- Implement complete task CRUD operations
- Establish secure data persistence

### Phase 1 — Backend Core API & Database

#### Step 1: Project Setup
- Initialize FastAPI project structure
- Install required dependencies (fastapi, sqlmodel, uvicorn, psycopg2-binary)
- Set up project configuration

#### Step 2: Database Configuration
- Configure SQLModel with Neon PostgreSQL connection
- Set up database URL from environment variables
- Create database engine and session

#### Step 3: Database Models
- Define User model with fields: id, email, hashed_password, timestamps
- Define Task model with fields: id, title, description, completed, user_id, timestamps
- Establish relationships between User and Task models

#### Step 4: Database Migrations
- Implement schema creation/initialization script
- Create tables in database
- Set up connection pooling

#### Step 5: API Endpoints Implementation
- Create task router with all CRUD operations
- Implement POST /api/tasks - Create task
- Implement GET /api/tasks - List user tasks
- Implement GET /api/tasks/{task_id} - Get specific task
- Implement PUT /api/tasks/{task_id} - Update task
- Implement DELETE /api/tasks/{task_id} - Delete task
- Implement PATCH /api/tasks/{task_id}/toggle - Toggle completion

#### Step 6: Business Logic
- Enforce task ownership using user_id (temporary trust model)
- Validate input data using Pydantic models
- Return consistent JSON responses

#### Step 7: Error Handling
- Implement proper exception handling
- Return appropriate HTTP status codes
- Create custom error responses

#### Step 8: Testing
- Test all endpoints using HTTP client
- Verify data persistence in database
- Ensure all operations work correctly

### Deliverables:
- Fully working backend API with persistent storage
- All endpoints tested via HTTP client
- Data persists in database
- Complete documentation of API endpoints

### Quality Gates (must pass before completion):
- All endpoints return proper responses
- All task operations work correctly
- Data persists in database after server restart
- Input validation prevents invalid data
- Proper error handling implemented
- All core flows tested manually