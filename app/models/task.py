"""Task database model (SQLModel table)."""

from datetime import date

from sqlmodel import Field, SQLModel


class TaskModel(SQLModel, table=True):
    """Represents a task stored in the database."""

    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=255)
    notes: str | None = Field(default=None, max_length=1024)
    due_date: date | None = Field(default=None)
    priority: int | None = Field(default=None, ge=1, le=5)
    completed: bool = Field(default=False)
