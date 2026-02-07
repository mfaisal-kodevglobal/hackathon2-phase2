import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlmodel import Session, select
from db.session import engine
from models.task import Task
from models.user import User
import uuid


def test_database_connection():
    """Test database connection and verify data persistence"""
    try:
        with Session(engine) as session:
            # Create a test user
            user_id = uuid.uuid4()
            test_user = User(
                id=user_id,
                email="test@example.com",
                hashed_password="hashed_test_password"
            )
            session.add(test_user)
            
            # Create a test task associated with the user
            test_task = Task(
                title="Persistence Test Task",
                description="Testing data persistence in the database",
                completed=False,
                user_id=user_id
            )
            session.add(test_task)
            session.commit()
            
            print("Test data inserted successfully.")
            
            # Query the task back to verify persistence
            statement = select(Task).where(Task.title == "Persistence Test Task")
            saved_task = session.exec(statement).first()
            
            if saved_task:
                print(f"Data persistence verified. Task retrieved: {saved_task.title}")
                print(f"Task ID: {saved_task.id}")
                print(f"Associated User ID: {saved_task.user_id}")
                
                # Clean up test data
                session.delete(saved_task)
                session.delete(test_user)
                session.commit()
                print("Test data cleaned up successfully.")
            else:
                print("ERROR: Could not retrieve test task from database.")
                
    except Exception as e:
        print(f"ERROR in database test: {str(e)}")


if __name__ == "__main__":
    test_database_connection()