# Spec 1: Backend Core API & Database Specification

## Overview
This specification defines the backend infrastructure for the full-stack todo application, focusing on database schema, API endpoints, and data persistence mechanisms.

## Database Schema

### User Model
- `id`: UUID (primary key, default: gen_random_uuid())
- `email`: String (unique, indexed)
- `hashed_password`: String
- `created_at`: DateTime (default: current timestamp)
- `updated_at`: DateTime (default: current timestamp, auto-update)

### Task Model
- `id`: UUID (primary key, default: gen_random_uuid())
- `title`: String (max length: 255, required)
- `description`: Text (optional)
- `completed`: Boolean (default: False)
- `user_id`: UUID (foreign key to User.id, required)
- `created_at`: DateTime (default: current timestamp)
- `updated_at`: DateTime (default: current timestamp, auto-update)

## API Endpoints

### Task Operations
- `POST /api/tasks` - Create a new task
- `GET /api/tasks` - List all tasks for a user
- `GET /api/tasks/{task_id}` - Get a specific task
- `PUT /api/tasks/{task_id}` - Update a task
- `DELETE /api/tasks/{task_id}` - Delete a task
- `PATCH /api/tasks/{task_id}/toggle` - Toggle task completion status

### Request/Response Format
All requests and responses use JSON format with consistent structure.

## Dependencies
- FastAPI
- SQLModel
- Neon PostgreSQL
- Pydantic
- Uvicorn

## Error Handling
Standard HTTP status codes with descriptive error messages:
- 200: Success
- 201: Created
- 400: Bad Request
- 404: Not Found
- 500: Internal Server Error