"""Task API router.

Defines HTTP endpoints for task CRUD operations. Maps HTTP concerns
(status codes, error responses) to service layer operations.

Spec Reference: specs/example-task-tracker-api/design.md — API Contracts
"""

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, HTTPException, Query, status

from src.models.task import Task, TaskCreate, TaskPriority, TaskStatus, TaskUpdate
from src.repositories.task_repository import TaskRepository
from src.services.task_service import (
    InvalidStatusTransitionError,
    TaskNotFoundError,
    TaskService,
)

router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])

# Initialize repository and service
# In a production application, these would be injected via dependency injection
_repository = TaskRepository()
_service = TaskService(_repository)


def get_service() -> TaskService:
    """Get the task service instance.

    Returns:
        The singleton TaskService instance.
    """
    return _service


def reset_service() -> TaskService:
    """Reset the service with a fresh repository.

    Used for testing to ensure clean state between tests.

    Returns:
        A new TaskService instance with an empty repository.
    """
    global _repository, _service
    _repository = TaskRepository()
    _service = TaskService(_repository)
    return _service


@router.post(
    "",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Create a new task with the provided data. "
    "Status defaults to 'pending'.",
)
def create_task(task_data: TaskCreate) -> Task:
    """Create a new task.

    Spec Reference: REQ-001

    Args:
        task_data: The task creation payload.

    Returns:
        The created task with generated ID and timestamps.
    """
    return _service.create_task(task_data)


@router.get(
    "/{task_id}",
    response_model=Task,
    summary="Get a task by ID",
    description="Retrieve a single task by its unique identifier.",
)
def get_task(task_id: UUID) -> Task:
    """Retrieve a task by ID.

    Spec Reference: REQ-002

    Args:
        task_id: The UUID of the task.

    Returns:
        The task data.

    Raises:
        HTTPException: 404 if the task is not found.
    """
    try:
        return _service.get_task(task_id)
    except TaskNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "not_found",
                "message": f"Task not found: {task_id}",
            },
        )


@router.get(
    "",
    response_model=list[Task],
    summary="List tasks",
    description="Retrieve all tasks, optionally filtered by status "
    "and/or priority.",
)
def list_tasks(
    task_status: Optional[TaskStatus] = Query(
        None, alias="status", description="Filter by task status"
    ),
    priority: Optional[TaskPriority] = Query(
        None, description="Filter by task priority"
    ),
) -> list[Task]:
    """List tasks with optional filters.

    Spec Reference: REQ-003

    Args:
        task_status: Optional status filter.
        priority: Optional priority filter.

    Returns:
        List of tasks matching the filters.
    """
    return _service.list_tasks(status=task_status, priority=priority)


@router.patch(
    "/{task_id}",
    response_model=Task,
    summary="Update a task",
    description="Partially update a task. Only provided fields are changed. "
    "Status transitions are validated.",
)
def update_task(task_id: UUID, update_data: TaskUpdate) -> Task:
    """Update a task with partial data.

    Spec Reference: REQ-004, REQ-006

    Args:
        task_id: The UUID of the task to update.
        update_data: Fields to update.

    Returns:
        The updated task.

    Raises:
        HTTPException: 404 if task not found, 400 if invalid status transition.
    """
    try:
        return _service.update_task(task_id, update_data)
    except TaskNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "not_found",
                "message": f"Task not found: {task_id}",
            },
        )
    except InvalidStatusTransitionError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "error": "invalid_status_transition",
                "message": str(e),
                "fields": {
                    "status": {
                        "current": e.current_status.value,
                        "requested": e.requested_status.value,
                        "allowed": [s.value for s in e.allowed_transitions],
                    }
                },
            },
        )


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Permanently remove a task by its ID.",
)
def delete_task(task_id: UUID) -> None:
    """Delete a task.

    Spec Reference: REQ-005

    Args:
        task_id: The UUID of the task to delete.

    Raises:
        HTTPException: 404 if the task is not found.
    """
    try:
        _service.delete_task(task_id)
    except TaskNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "not_found",
                "message": f"Task not found: {task_id}",
            },
        )
