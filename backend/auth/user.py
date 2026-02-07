from sqlmodel import Session, select
from models.user import User, UserCreate, UserRead
from auth.jwt import hash_password
from typing import Optional


def create_user(*, session: Session, user_create: UserCreate) -> User:
    """Create a new user. Note: Better Auth manages its own users."""
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user_create.email)).first()
    if existing_user:
        raise ValueError("Email already registered")
    
    # Create the user object with string ID
    import uuid
    db_user = User(
        id=str(uuid.uuid4()),
        email=user_create.email,
        name=user_create.email.split('@')[0]
    )
    
    # Add to session and commit
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    
    return db_user


def get_user_by_email(*, session: Session, email: str) -> Optional[User]:
    """Get a user by email."""
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()
    return user


def get_user_by_id(*, session: Session, user_id: str) -> Optional[User]:
    """Get a user by ID."""
    # IDs are now strings (Better Auth format)
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    return user