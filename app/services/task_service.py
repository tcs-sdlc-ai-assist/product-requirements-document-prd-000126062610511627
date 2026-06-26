"""Service layer for Task business logic."""

import logging

from fastapi import HTTPException
from sqlmodel import Session

from app.models.task import TaskModel
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate

logger = logging.getLogger(__name__)

# Module-level singleton so every TaskService instance shares the same repository.
_repository = TaskRepository()


class TaskService:
    """Orchestrates task operations between the router and the repository."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def create_task(self, task_data: TaskCreate) -> TaskModel:
        """Create and return a new task."""
        return _repository.create_task(self._session, task_data)

    def get_task(self, task_id: int) -> TaskModel:
        """Return a task by id, or raise 404."""
        task = _repository.get_task(self._session, task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    def list_tasks(
        self,
        completed: bool | None = None,
        sort_by: str | None = None,
        search: str | None = None,
    ) -> list[TaskModel]:
        """Return tasks with optional filters."""
        return _repository.list_tasks(
            self._session,
            completed=completed,
            sort_by=sort_by,
            search=search,
        )

    def update_task(self, task_id: int, task_data: TaskUpdate) -> TaskModel:
        """Update an existing task, or raise 404."""
        task = _repository.update_task(self._session, task_id, task_data)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by id, or raise 404."""
        deleted = _repository.delete_task(self._session, task_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Task not found")
