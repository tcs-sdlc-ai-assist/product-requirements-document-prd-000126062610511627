"""Task API router — CRUD endpoints for task management."""

import logging

from fastapi import APIRouter, Depends, Query
from sqlmodel import Session

from app.core.database import get_session
from app.models.task import TaskModel
from app.schemas.task import TaskCreate, TaskUpdate
from app.services.task_service import TaskService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])


@router.post("", status_code=201, response_model=TaskModel)
def create_task(
    task_data: TaskCreate,
    session: Session = Depends(get_session),
) -> TaskModel:
    """Create a new task."""
    service = TaskService(session)
    return service.create_task(task_data)


@router.get("", response_model=list[TaskModel])
def list_tasks(
    completed: bool | None = Query(default=None),
    sort_by: str | None = Query(default=None),
    search: str | None = Query(default=None),
    session: Session = Depends(get_session),
) -> list[TaskModel]:
    """Return tasks with optional filtering, sorting, and search."""
    service = TaskService(session)
    return service.list_tasks(completed=completed, sort_by=sort_by, search=search)


@router.get("/{task_id}", response_model=TaskModel)
def get_task(
    task_id: int,
    session: Session = Depends(get_session),
) -> TaskModel:
    """Return a single task by its id."""
    service = TaskService(session)
    return service.get_task(task_id)


@router.patch("/{task_id}", response_model=TaskModel)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    session: Session = Depends(get_session),
) -> TaskModel:
    """Partially update an existing task."""
    service = TaskService(session)
    return service.update_task(task_id, task_data)


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    session: Session = Depends(get_session),
) -> None:
    """Delete a task by its id."""
    service = TaskService(session)
    service.delete_task(task_id)
