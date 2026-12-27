"""
StudentHub MySQL database layer.

Edit DATABASE_URL below with your local MySQL username and password,
or set the DATABASE_URL environment variable before starting app.py.
"""
import os

from sqlalchemy import Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

# Replace YOUR_PASSWORD with your MySQL password.
# If it contains special URL characters (@, /, #, :, etc.), URL-encode them.
# Example: @ becomes %40.
DEFAULT_DATABASE_URL = (
    "mysql+pymysql://root:Viratrev_18@127.0.0.1:3306/student_db"
)
DATABASE_URL = os.environ.get("DATABASE_URL", DEFAULT_DATABASE_URL)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=1800,
    echo=False,
)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    department: Mapped[str] = mapped_column(String(80), nullable=False)
    gender: Mapped[str] = mapped_column(String(30), nullable=False)


def init_db():
    """Create the students table if it does not already exist."""
    Base.metadata.create_all(bind=engine)
