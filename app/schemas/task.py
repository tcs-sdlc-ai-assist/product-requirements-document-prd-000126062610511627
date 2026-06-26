"""Pydantic v2 request/response schemas for tasks."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    model_config = ConfigDict(strict=False)

    title: str = Field(..., min_length=1, max_length=255)
    notes: str | None = Field(default=None, max_length=1024)
    due_date: date | None = Field(default=None)
    priority: int | None = Field(default=None, ge=1, le=5)
    completed: bool = Field(default=False)

    @field_validator("due_date")
    @classmethod
    def due_date_must_be_today_or_future(cls, value: date | None) -> date | None:
        """Reject due dates in the past."""
        if value is not None and value < date.today():
            raise ValueError("due_date must be today or in the future")
        return value


class TaskUpdate(BaseModel):
    """Schema for partially updating an existing task."""

    model_config = ConfigDict(strict=False)

    title: str | None = Field(default=None, min_length=1, max_length=255)
    notes: str | None = Field(default=None, max_length=1024)
    due_date: date | None = Field(default=None)
    priority: int | None = Field(default=None, ge=1, le=5)
    completed: bool | None = Field(default=None)

    @field_validator("due_date")
    @classmethod
    def due_date_must_be_today_or_future(cls, value: date | None) -> date | None:
        """Reject due dates in the past when a value is provided."""
        if value is not None and value < date.today():
            raise ValueError("due_date must be today or in the future")
        return value
