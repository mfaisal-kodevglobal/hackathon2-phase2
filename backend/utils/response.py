from typing import Any, Dict
from fastapi import HTTPException
from fastapi.responses import JSONResponse


class APIResponse:
    """Standardized API response format"""
    
    @staticmethod
    def success(data: Any = None, message: str = "Success", status_code: int = 200) -> Dict:
        return {
            "success": True,
            "message": message,
            "data": data,
            "status_code": status_code
        }
    
    @staticmethod
    def error(message: str = "Error occurred", status_code: int = 400, details: Any = None) -> Dict:
        return {
            "success": False,
            "message": message,
            "data": details,
            "status_code": status_code
        }


def create_error_response(message: str, status_code: int, details: Any = None):
    """Create standardized error response"""
    return JSONResponse(
        status_code=status_code,
        content=APIResponse.error(message=message, status_code=status_code, details=details)
    )


def create_success_response(data: Any = None, message: str = "Success", status_code: int = 200):
    """Create standardized success response"""
    return JSONResponse(
        status_code=status_code,
        content=APIResponse.success(data=data, message=message, status_code=status_code)
    )