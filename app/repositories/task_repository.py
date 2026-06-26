"""Repository layer for Task CRUD operations."""

import logging

from sqlmodel import Session, or_, select

from app.models.task import TaskModel
from app.schemas.task import TaskCreate, TaskUpdate

logger = logging.getLogger(__name__)


class TaskRepository:
    """Encapsulates all database access for tasks."""

    def create_task(self, session: Session, task_data: TaskCreate) -> TaskModel:
        """Persist a new task and return the refreshed instance."""
        task = TaskModel(**task_data.model_dump())
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    def get_task(self, session: Session, task_id: int) -> TaskModel | None:
        """Return a single task by primary key, or ``None``."""
        statement = select(TaskModel).where(TaskModel.id == task_id)
        return session.exec(statement).first()

    def list_tasks(
        self,
        session: Session,
        completed: bool | None = None,
        sort_by: str | None = None,
        search: str | None = None,
    ) -> list[TaskModel]:
        """Return tasks with optional filtering, searching, and sorting."""
        statement = select(TaskModel)

        if completed is not None:
            statement = statement.where(TaskModel.completed == completed)

        if search:
            statement = statement.where(
                or_(
                    TaskModel.title.ilike(f"%{search}%"),  # type: ignore[union-attr]
                    TaskModel.notes.ilike(f"%{search}%"),  # type: ignore[union-attr]
                )
            )

        if sort_by in ("due_date", "priority"):
            order_column = getattr(TaskModel, sort_by)
            statement = statement.order_by(order_column)

        results = session.exec(statement).all()
        return list(results)

    def update_task(
        self,
        session: Session,
        task_id: int,
        task_data: TaskUpdate,
    ) -> TaskModel | None:
        """Apply partial updates to an existing task.

        Returns the updated task, or ``None`` if the task was not found.
        """
        task = self.get_task(session, task_id)
        if task is None:
            return None

        update_fields = task_data.model_dump(exclude_unset=True)
        for field, value in update_fields.items():
            setattr(task, field, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    def delete_task(self, session: Session, task_id: int) -> bool:
        """Delete a task by id.

        Returns ``True`` if the task was found and deleted, ``False`` otherwise.
        """
        task = self.get_task(session, task_id)
        if task is None:
            return False

        session.delete(task)
        session.commit()
        return True
