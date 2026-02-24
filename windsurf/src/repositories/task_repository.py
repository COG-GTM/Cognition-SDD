"""Task repository for in-memory data storage.

Provides CRUD operations on tasks using a dictionary-based in-memory store.
This abstraction allows swapping the storage backend without changing
the service or API layers.

Spec Reference: specs/example-task-tracker-api/design.md — Component 3
"""

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID, uuid4

from src.models.task import Task, TaskCreate, TaskPriority, TaskStatus, TaskUpdate


class TaskRepository:
    """In-memory task storage with CRUD operations.

    Stores tasks in a dictionary keyed by UUID. Handles ID generation
    and timestamp management.
    """

    def __init__(self) -> None:
        """Initialize an empty task store."""
        self._store: dict[UUID, Task] = {}

    def create(self, task_data: TaskCreate) -> Task:
        """Create a new task and store it.

        Generates a unique ID and sets creation/update timestamps.

        Args:
            task_data: Validated task creation data.

        Returns:
            The created task with generated ID and timestamps.
        """
        now = datetime.now(timezone.utc)
        task = Task(
            id=uuid4(),
            title=task_data.title,
            description=task_data.description,
            status=TaskStatus.PENDING,
            priority=task_data.priority,
            created_at=now,
            updated_at=now,
        )
        self._store[task.id] = task
        return task

    def get_by_id(self, task_id: UUID) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The UUID of the task to retrieve.

        Returns:
            The task if found, None otherwise.
        """
        return self._store.get(task_id)

    def get_all(
        self,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
    ) -> list[Task]:
        """Retrieve all tasks, optionally filtered by status and/or priority.

        Args:
            status: Filter by this status (optional).
            priority: Filter by this priority (optional).

        Returns:
            List of tasks matching the filters. Empty list if no matches.
        """
        tasks = list(self._store.values())

        if status is not None:
            tasks = [t for t in tasks if t.status == status]

        if priority is not None:
            tasks = [t for t in tasks if t.priority == priority]

        return tasks

    def update(self, task_id: UUID, update_data: TaskUpdate) -> Optional[Task]:
        """Update an existing task with partial data.

        Only fields that are explicitly set (not None) in update_data
        will be modified. The updated_at timestamp is always refreshed.

        Args:
            task_id: The UUID of the task to update.
            update_data: Fields to update (None fields are skipped).

        Returns:
            The updated task if found, None otherwise.
        """
        task = self._store.get(task_id)
        if task is None:
            return None

        update_fields = update_data.model_dump(exclude_none=True)
        updated_task = task.model_copy(
            update={
                **update_fields,
                "updated_at": datetime.now(timezone.utc),
            }
        )
        self._store[task_id] = updated_task
        return updated_task

    def delete(self, task_id: UUID) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The UUID of the task to delete.

        Returns:
            True if the task was deleted, False if not found.
        """
        if task_id in self._store:
            del self._store[task_id]
            return True
        return False

    def clear(self) -> None:
        """Remove all tasks from the store.

        Primarily used for testing.
        """
        self._store.clear()
