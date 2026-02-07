from sqlmodel import SQLModel
from db.session import engine
from models.user import User
from models.task import Task


def create_db_and_tables():
    SQLModel.metadata.create_all(bind=engine)


if __name__ == "__main__":
    create_db_and_tables()