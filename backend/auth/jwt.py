from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from config import settings
from models.user import User
from sqlmodel import Session, select
from db.session import get_session
import uuid


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Security scheme for API docs
security = HTTPBearer()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)


def hash_password(password: str) -> str:
    """Hash a plain password."""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str):
    """Decode a JWT access token and return the payload."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
):
    """Get the current user from the JWT token or Better Auth session."""
    from models.task import Task # Import Task within the function to satisfy SQLModel registry
    token = credentials.credentials.strip() # Strip whitespace
    
    # Try Better Auth session fallback
    from sqlalchemy import text
    try:
        # Better Auth tokens can be matched against 'token' OR 'id' in some cases
        # We also check for 'session' table with and without quotes just in case
        print(f"DEBUG: Authenticating token (len={len(token)}): {token[:5]}...")
        
        # Check 'token' column
        query_token = text('SELECT "userId" FROM "session" WHERE token = :token')
        result = session.execute(query_token, {"token": token}).first()
        
        # Fallback to 'id' column if 'token' match fails
        if not result:
            query_id = text('SELECT "userId" FROM "session" WHERE id = :token')
            result = session.execute(query_id, {"token": token}).first()
        
        if result:
            user_id = result[0]
            print(f"DEBUG: Session found for user_id: {user_id}")
            statement = select(User).where(User.id == user_id)
            user = session.exec(statement).first()
            if user:
                print(f"DEBUG: User {user.email} authenticated via Better Auth session")
                return user
            else:
                print(f"DEBUG: User ID {user_id} not found in 'user' table")
        else:
            print("DEBUG: No session match found in database for this token")
    except Exception as e:
        print(f"DEBUG: Better Auth session check failed: {e}")

    # Fallback to standard JWT decoding
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = payload.get("sub")
        
        if user_id:
            statement = select(User).where(User.id == user_id)
            user = session.exec(statement).first()
            if user:
                print(f"DEBUG: User {user.email} authenticated via JWT")
                return user
    except Exception as e:
        print(f"DEBUG: JWT validation failed: {e}")

    print("DEBUG: Final authentication failure. Returning 401.")
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )