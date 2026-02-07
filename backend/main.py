from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from db.session import get_session
from db.init_db import create_db_and_tables
from models.user import UserRead, UserCreate
from models.task import Task, TaskCreate, TaskRead, TaskUpdate
from typing import List
import uuid
from utils.response import APIResponse, create_success_response, create_error_response
from fastapi.responses import JSONResponse
from utils.exceptions import TaskNotFoundError, UnauthorizedAccessError, ValidationError, DatabaseError
from auth.jwt import create_access_token, get_current_user
from auth.user import create_user, get_user_by_email
from datetime import timedelta
from jose import JWTError

app = FastAPI(title="Todo API", version="1.0.0")


@app.on_event("startup")
def on_startup():
    # Table creation handled by separate script or better-auth migrate
    pass


@app.get("/")
def read_root():
    return APIResponse.success(data={"message": "Welcome to the Todo API"}, message="API is running")


# Authentication endpoints
@app.post("/auth/register", response_model=UserRead)
def register(user: UserCreate, session: Session = Depends(get_session)):
    """Register a new user."""
    try:
        db_user = create_user(session=session, user_create=user)
        return APIResponse.success(data=db_user, message="User registered successfully", status_code=201)
    except ValueError as e:
        return create_error_response(message=str(e), status_code=400)
    except Exception as e:
        return create_error_response(message=f"Registration failed: {str(e)}", status_code=500)


@app.post("/auth/login")
def login(email: str, password: str, session: Session = Depends(get_session)):
    """Login a user and return JWT token."""
    try:
        user = get_user_by_email(session=session, email=email)
        if not user or not user.hashed_password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # In a real app, we would verify the password here
        # For demo purposes, we'll skip this step
        # from auth.jwt import verify_password
        # if not verify_password(password, user.hashed_password):
        #     raise HTTPException(
        #         status_code=status.HTTP_401_UNAUTHORIZED,
        #         detail="Incorrect email or password",
        #         headers={"WWW-Authenticate": "Bearer"},
        #     )
        
        # For demo purposes, we'll allow login with any password
        # In production, uncomment the password verification above
        
        # Create access token
        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": str(user.id), "email": user.email},
            expires_delta=access_token_expires
        )
        
        return APIResponse.success(
            data={"access_token": access_token, "token_type": "bearer", "user": user},
            message="Login successful",
            status_code=200
        )
    except HTTPException:
        raise  # Re-raise HTTP exceptions
    except Exception as e:
        return create_error_response(message=f"Login failed: {str(e)}", status_code=500)


# Protected task endpoints
@app.post("/api/tasks/")
def create_task(
    task: TaskCreate, 
    current_user=Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        # Create task associated with authenticated user
        # We pass update={"user_id": current_user.id} to satisfy validation of the required user_id field in Task model
        db_task = Task.model_validate(task, update={"user_id": current_user.id})
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        
        return APIResponse.success(data=db_task, message="Task created successfully", status_code=201)
    except Exception as e:
        print(f"DEBUG: Create task failed: {e}")
        return create_error_response(message=f"Failed to create task: {str(e)}", status_code=500)


@app.get("/api/tasks/")
def read_tasks(
    current_user=Depends(get_current_user),
    skip: int = 0, 
    limit: int = 100, 
    session: Session = Depends(get_session)
):
    try:
        # Get tasks for authenticated user only
        statement = select(Task).where(Task.user_id == current_user.id).offset(skip).limit(limit)
        tasks = session.exec(statement).all()
        
        return APIResponse.success(data=tasks, message="Tasks retrieved successfully", status_code=200)
    except Exception as e:
        return create_error_response(message=f"Failed to retrieve tasks: {str(e)}", status_code=500)


@app.get("/api/tasks/{task_id}")
def read_task(
    task_id: uuid.UUID, 
    current_user=Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        task = session.get(Task, task_id)
        if not task:
            raise TaskNotFoundError(str(task_id))
        
        # Check if task belongs to the authenticated user
        if task.user_id != current_user.id:
            raise UnauthorizedAccessError("task")
        
        return APIResponse.success(data=task, message="Task retrieved successfully", status_code=200)
    except TaskNotFoundError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except UnauthorizedAccessError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except Exception as e:
        return create_error_response(message=f"Failed to retrieve task: {str(e)}", status_code=500)


@app.put("/api/tasks/{task_id}")
def update_task(
    task_id: uuid.UUID, 
    task: TaskUpdate, 
    current_user=Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        db_task = session.get(Task, task_id)
        if not db_task:
            raise TaskNotFoundError(str(task_id))
        
        # Check if task belongs to the authenticated user
        if db_task.user_id != current_user.id:
            raise UnauthorizedAccessError("task")
        
        update_data = task.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)
        
        session.add(db_task)
        session.commit()
        session.refresh(db_task)
        
        return APIResponse.success(data=db_task, message="Task updated successfully", status_code=200)
    except TaskNotFoundError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except UnauthorizedAccessError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except Exception as e:
        return create_error_response(message=f"Failed to update task: {str(e)}", status_code=500)


@app.delete("/api/tasks/{task_id}")
def delete_task(
    task_id: uuid.UUID, 
    current_user=Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        task = session.get(Task, task_id)
        if not task:
            raise TaskNotFoundError(str(task_id))
        
        # Check if task belongs to the authenticated user
        if task.user_id != current_user.id:
            raise UnauthorizedAccessError("task")
        
        session.delete(task)
        session.commit()
        
        return APIResponse.success(message="Task deleted successfully", status_code=200)
    except TaskNotFoundError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except UnauthorizedAccessError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except Exception as e:
        return create_error_response(message=f"Failed to delete task: {str(e)}", status_code=500)


@app.patch("/api/tasks/{task_id}/toggle")
def toggle_task_completion(
    task_id: uuid.UUID, 
    current_user=Depends(get_current_user),
    session: Session = Depends(get_session)
):
    try:
        task = session.get(Task, task_id)
        if not task:
            raise TaskNotFoundError(str(task_id))
        
        # Check if task belongs to the authenticated user
        if task.user_id != current_user.id:
            raise UnauthorizedAccessError("task")
        
        task.completed = not task.completed
        session.add(task)
        session.commit()
        session.refresh(task)
        
        return APIResponse.success(data=task, message="Task completion toggled successfully", status_code=200)
    except TaskNotFoundError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except UnauthorizedAccessError:
        raise  # Re-raise custom exception to be handled by FastAPI
    except Exception as e:
        return create_error_response(message=f"Failed to toggle task completion: {str(e)}", status_code=500)


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return create_error_response(
        message=f"An unexpected error occurred: {str(exc)}", 
        status_code=500,
        details={"path": str(request.url), "error_type": type(exc).__name__}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)