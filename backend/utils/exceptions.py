from fastapi import HTTPException, status


class TaskNotFoundError(HTTPException):
    def __init__(self, task_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID {task_id} not found"
        )


class UnauthorizedAccessError(HTTPException):
    def __init__(self, resource: str = "resource"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Access denied: You don't have permission to access this {resource}"
        )


class ValidationError(HTTPException):
    def __init__(self, message: str = "Validation error"):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )


class DatabaseError(HTTPException):
    def __init__(self, message: str = "Database error occurred"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=message
        )


class DuplicateResourceError(HTTPException):
    def __init__(self, resource: str = "resource"):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{resource.capitalize()} already exists"
        )