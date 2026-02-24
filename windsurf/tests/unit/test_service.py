"""Unit tests for task service.

Spec Reference: TASK-003, TASK-005 — Task Service and Status Transitions
Tests verify business logic including status transition enforcement.
"""

from uuid import uuid4

import pytest

from src.models.task import TaskCreate, TaskPriority, TaskStatus, TaskUpdate
from src.repositories.task_repository import TaskRepository
from src.services.task_service import (
    InvalidStatusTransitionError,
    TaskNotFoundError,
    TaskService,
)


@pytest.fixture
def repository() -> TaskRepository:
    """Create a fresh repository for each test."""
    return TaskRepository()


@pytest.fixture
def service(repository: TaskRepository) -> TaskService:
    """Create a service with a fresh repository."""
    return TaskService(repository)


@pytest.fixture
def sample_task_data() -> TaskCreate:
    """Create sample task data for testing."""
    return TaskCreate(
        title="Test Task",
        description="A test task",
        priority=TaskPriority.MEDIUM,
    )


class TestCreateTask:
    """Tests for service create_task method."""

    def test_service_create_task_delegates_to_repository(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify create_task returns a task with correct data."""
        task = service.create_task(sample_task_data)
        assert task.title == "Test Task"
        assert task.priority == TaskPriority.MEDIUM
        assert task.status == TaskStatus.PENDING
        assert task.id is not None


class TestGetTask:
    """Tests for service get_task method."""

    def test_service_get_task_returns_task(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify an existing task can be retrieved."""
        created = service.create_task(sample_task_data)
        retrieved = service.get_task(created.id)
        assert retrieved.id == created.id

    def test_service_get_task_raises_not_found(
        self, service: TaskService
    ) -> None:
        """Verify TaskNotFoundError is raised for non-existent ID."""
        with pytest.raises(TaskNotFoundError):
            service.get_task(uuid4())


class TestListTasks:
    """Tests for service list_tasks method."""

    def test_service_list_tasks_returns_all(
        self, service: TaskService
    ) -> None:
        """Verify all tasks are returned when no filters applied."""
        service.create_task(
            TaskCreate(title="Task 1", priority=TaskPriority.LOW)
        )
        service.create_task(
            TaskCreate(title="Task 2", priority=TaskPriority.HIGH)
        )
        tasks = service.list_tasks()
        assert len(tasks) == 2

    def test_service_list_tasks_with_filters(
        self, service: TaskService
    ) -> None:
        """Verify filtering passes through to repository."""
        service.create_task(
            TaskCreate(title="Low", priority=TaskPriority.LOW)
        )
        service.create_task(
            TaskCreate(title="High", priority=TaskPriority.HIGH)
        )
        tasks = service.list_tasks(priority=TaskPriority.HIGH)
        assert len(tasks) == 1
        assert tasks[0].title == "High"


class TestUpdateTask:
    """Tests for service update_task method."""

    def test_service_update_task_delegates_to_repository(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify update modifies the task correctly."""
        created = service.create_task(sample_task_data)
        updated = service.update_task(
            created.id, TaskUpdate(title="Updated")
        )
        assert updated.title == "Updated"

    def test_service_update_task_raises_not_found(
        self, service: TaskService
    ) -> None:
        """Verify TaskNotFoundError for non-existent task."""
        with pytest.raises(TaskNotFoundError):
            service.update_task(uuid4(), TaskUpdate(title="Nothing"))


class TestDeleteTask:
    """Tests for service delete_task method."""

    def test_service_delete_task_delegates_to_repository(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify delete removes the task."""
        created = service.create_task(sample_task_data)
        service.delete_task(created.id)
        with pytest.raises(TaskNotFoundError):
            service.get_task(created.id)

    def test_service_delete_task_raises_not_found(
        self, service: TaskService
    ) -> None:
        """Verify TaskNotFoundError for non-existent task."""
        with pytest.raises(TaskNotFoundError):
            service.delete_task(uuid4())


class TestStatusTransitions:
    """Tests for status transition validation.

    Spec Reference: REQ-006 — Status Transition Rules
    """

    def test_transition_pending_to_in_progress_allowed(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify pending → in_progress is valid."""
        task = service.create_task(sample_task_data)
        updated = service.update_task(
            task.id, TaskUpdate(status=TaskStatus.IN_PROGRESS)
        )
        assert updated.status == TaskStatus.IN_PROGRESS

    def test_transition_pending_to_cancelled_allowed(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify pending → cancelled is valid."""
        task = service.create_task(sample_task_data)
        updated = service.update_task(
            task.id, TaskUpdate(status=TaskStatus.CANCELLED)
        )
        assert updated.status == TaskStatus.CANCELLED

    def test_transition_in_progress_to_completed_allowed(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify in_progress → completed is valid."""
        task = service.create_task(sample_task_data)
        service.update_task(
            task.id, TaskUpdate(status=TaskStatus.IN_PROGRESS)
        )
        updated = service.update_task(
            task.id, TaskUpdate(status=TaskStatus.COMPLETED)
        )
        assert updated.status == TaskStatus.COMPLETED

    def test_transition_in_progress_to_cancelled_allowed(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify in_progress → cancelled is valid."""
        task = service.create_task(sample_task_data)
        service.update_task(
            task.id, TaskUpdate(status=TaskStatus.IN_PROGRESS)
        )
        updated = service.update_task(
            task.id, TaskUpdate(status=TaskStatus.CANCELLED)
        )
        assert updated.status == TaskStatus.CANCELLED

    def test_transition_completed_to_any_rejected(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify completed tasks cannot transition to any other status."""
        task = service.create_task(sample_task_data)
        service.update_task(
            task.id, TaskUpdate(status=TaskStatus.IN_PROGRESS)
        )
        service.update_task(
            task.id, TaskUpdate(status=TaskStatus.COMPLETED)
        )

        with pytest.raises(InvalidStatusTransitionError) as exc_info:
            service.update_task(
                task.id, TaskUpdate(status=TaskStatus.PENDING)
            )
        assert exc_info.value.current_status == TaskStatus.COMPLETED
        assert exc_info.value.allowed_transitions == []

    def test_transition_cancelled_to_any_rejected(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify cancelled tasks cannot transition to any other status."""
        task = service.create_task(sample_task_data)
        service.update_task(
            task.id, TaskUpdate(status=TaskStatus.CANCELLED)
        )

        with pytest.raises(InvalidStatusTransitionError) as exc_info:
            service.update_task(
                task.id, TaskUpdate(status=TaskStatus.PENDING)
            )
        assert exc_info.value.current_status == TaskStatus.CANCELLED

    def test_transition_same_status_allowed(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify transitioning to the same status is a no-op (allowed)."""
        task = service.create_task(sample_task_data)
        updated = service.update_task(
            task.id, TaskUpdate(status=TaskStatus.PENDING)
        )
        assert updated.status == TaskStatus.PENDING

    def test_transition_pending_to_completed_rejected(
        self, service: TaskService, sample_task_data: TaskCreate
    ) -> None:
        """Verify pending → completed is not a valid transition."""
        task = service.create_task(sample_task_data)
        with pytest.raises(InvalidStatusTransitionError):
            service.update_task(
                task.id, TaskUpdate(status=TaskStatus.COMPLETED)
            )
