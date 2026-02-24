"""Task service containing business logic.

Handles validation, status transition enforcement, and delegates
data operations to the repository layer.

Spec Reference: specs/example-task-tracker-api/design.md — Component 2
"""

from typing import Optional
from uuid import UUID

from src.models.task import (
    Task,
    TaskCreate,
    TaskPriority,
    TaskStatus,
    TaskUpdate,
)
from src.repositories.task_repository import TaskRepository


class TaskNotFoundError(Exception):
    """Raised when a task cannot be found by ID.

    Spec Reference: REQ-002, REQ-004, REQ-005
    """

    def __init__(self, task_id: UUID) -> None:
        self.task_id = task_id
        super().__init__(f"Task not found: {task_id}")


class InvalidStatusTransitionError(Exception):
    """Raised when an invalid status transition is attempted.

    Spec Reference: REQ-006

    Args:
        current_status: The task's current status.
        requested_status: The status that was requested.
        allowed_transitions: List of statuses the task can transition to.
    """

    def __init__(
        self,
        current_status: TaskStatus,
        requested_status: TaskStatus,
        allowed_transitions: list[TaskStatus],
    ) -> None:
        self.current_status = current_status
        self.requested_status = requested_status
        self.allowed_transitions = allowed_transitions
        allowed_str = ", ".join(s.value for s in allowed_transitions)
        super().__init__(
            f"Cannot transition from '{current_status.value}' to "
            f"'{requested_status.value}'. "
            f"Allowed transitions: [{allowed_str}]"
        )


# Valid status transitions as defined in the design spec
VALID_TRANSITIONS: dict[TaskStatus, list[TaskStatus]] = {
    TaskStatus.PENDING: [TaskStatus.IN_PROGRESS, TaskStatus.CANCELLED],
    TaskStatus.IN_PROGRESS: [TaskStatus.COMPLETED, TaskStatus.CANCELLED],
    TaskStatus.COMPLETED: [],
    TaskStatus.CANCELLED: [],
}


class TaskService:
    """Business logic layer for task operations.

    Coordinates between the API layer and the repository, enforcing
    business rules including status transition validation.
    """

    def __init__(self, repository: TaskRepository) -> None:
        """Initialize the service with a repository.

        Args:
            repository: The task repository for data operations.
        """
        self._repository = repository

    def create_task(self, task_data: TaskCreate) -> Task:
        """Create a new task.

        Spec Reference: REQ-001

        Args:
            task_data: Validated task creation data.

        Returns:
            The created task.
        """
        return self._repository.create(task_data)

    def get_task(self, task_id: UUID) -> Task:
        """Retrieve a task by ID.

        Spec Reference: REQ-002

        Args:
            task_id: The UUID of the task.

        Returns:
            The task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        task = self._repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def list_tasks(
        self,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
    ) -> list[Task]:
        """List all tasks with optional filters.

        Spec Reference: REQ-003

        Args:
            status: Filter by status (optional).
            priority: Filter by priority (optional).

        Returns:
            List of matching tasks.
        """
        return self._repository.get_all(status=status, priority=priority)

    def update_task(self, task_id: UUID, update_data: TaskUpdate) -> Task:
        """Update a task with partial data.

        Validates status transitions if a status change is requested.

        Spec Reference: REQ-004, REQ-006

        Args:
            task_id: The UUID of the task to update.
            update_data: Fields to update.

        Returns:
            The updated task.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
            InvalidStatusTransitionError: If the status transition is not allowed.
        """
        # Check task exists
        existing_task = self._repository.get_by_id(task_id)
        if existing_task is None:
            raise TaskNotFoundError(task_id)

        # Validate status transition if status is being changed
        if update_data.status is not None:
            self._validate_status_transition(
                existing_task.status, update_data.status
            )

        updated_task = self._repository.update(task_id, update_data)
        if updated_task is None:
            raise TaskNotFoundError(task_id)
        return updated_task

    def delete_task(self, task_id: UUID) -> None:
        """Delete a task.

        Spec Reference: REQ-005

        Args:
            task_id: The UUID of the task to delete.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        deleted = self._repository.delete(task_id)
        if not deleted:
            raise TaskNotFoundError(task_id)

    def _validate_status_transition(
        self, current: TaskStatus, requested: TaskStatus
    ) -> None:
        """Validate that a status transition is allowed.

        Spec Reference: REQ-006 — Status Transition Rules

        Same-status transitions are allowed (no-op).

        Args:
            current: The task's current status.
            requested: The requested new status.

        Raises:
            InvalidStatusTransitionError: If the transition is not in
                the VALID_TRANSITIONS map.
        """
        if current == requested:
            return

        allowed = VALID_TRANSITIONS.get(current, [])
        if requested not in allowed:
            raise InvalidStatusTransitionError(current, requested, allowed)
