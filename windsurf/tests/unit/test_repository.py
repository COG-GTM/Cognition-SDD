"""Unit tests for task repository.

Spec Reference: TASK-002 — Implement Task Repository
Tests verify CRUD operations on the in-memory task store.
"""

from uuid import uuid4

import pytest

from src.models.task import TaskCreate, TaskPriority, TaskStatus, TaskUpdate
from src.repositories.task_repository import TaskRepository


@pytest.fixture
def repository() -> TaskRepository:
    """Create a fresh repository for each test."""
    return TaskRepository()


@pytest.fixture
def sample_task_data() -> TaskCreate:
    """Create sample task data for testing."""
    return TaskCreate(
        title="Test Task",
        description="A test task description",
        priority=TaskPriority.HIGH,
    )


class TestCreate:
    """Tests for repository create operation."""

    def test_repository_create_returns_task_with_id(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify created task has a generated UUID."""
        task = repository.create(sample_task_data)
        assert task.id is not None

    def test_repository_create_sets_timestamps(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify created task has creation and update timestamps."""
        task = repository.create(sample_task_data)
        assert task.created_at is not None
        assert task.updated_at is not None

    def test_repository_create_sets_default_status_pending(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify created task defaults to pending status."""
        task = repository.create(sample_task_data)
        assert task.status == TaskStatus.PENDING

    def test_repository_create_preserves_input_fields(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify created task has the correct title, description, priority."""
        task = repository.create(sample_task_data)
        assert task.title == "Test Task"
        assert task.description == "A test task description"
        assert task.priority == TaskPriority.HIGH

    def test_repository_create_generates_unique_ids(
        self, repository: TaskRepository
    ) -> None:
        """Verify each created task gets a unique ID."""
        task1 = repository.create(
            TaskCreate(title="Task 1", priority=TaskPriority.LOW)
        )
        task2 = repository.create(
            TaskCreate(title="Task 2", priority=TaskPriority.LOW)
        )
        assert task1.id != task2.id


class TestGetById:
    """Tests for repository get_by_id operation."""

    def test_repository_get_by_id_returns_task(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify a stored task can be retrieved by its ID."""
        created = repository.create(sample_task_data)
        retrieved = repository.get_by_id(created.id)
        assert retrieved is not None
        assert retrieved.id == created.id
        assert retrieved.title == created.title

    def test_repository_get_by_id_returns_none_when_not_found(
        self, repository: TaskRepository
    ) -> None:
        """Verify None is returned for a non-existent ID."""
        result = repository.get_by_id(uuid4())
        assert result is None


class TestGetAll:
    """Tests for repository get_all operation."""

    def test_repository_get_all_returns_all_tasks(
        self, repository: TaskRepository
    ) -> None:
        """Verify all stored tasks are returned."""
        repository.create(
            TaskCreate(title="Task 1", priority=TaskPriority.LOW)
        )
        repository.create(
            TaskCreate(title="Task 2", priority=TaskPriority.HIGH)
        )
        tasks = repository.get_all()
        assert len(tasks) == 2

    def test_repository_get_all_returns_empty_list_when_no_tasks(
        self, repository: TaskRepository
    ) -> None:
        """Verify empty list is returned when store is empty."""
        tasks = repository.get_all()
        assert tasks == []

    def test_repository_get_all_filter_by_status(
        self, repository: TaskRepository
    ) -> None:
        """Verify filtering by status works correctly."""
        repository.create(
            TaskCreate(title="Task 1", priority=TaskPriority.LOW)
        )
        task2 = repository.create(
            TaskCreate(title="Task 2", priority=TaskPriority.HIGH)
        )
        # Update task2 to in_progress
        repository.update(
            task2.id, TaskUpdate(status=TaskStatus.IN_PROGRESS)
        )

        pending_tasks = repository.get_all(status=TaskStatus.PENDING)
        assert len(pending_tasks) == 1
        assert pending_tasks[0].title == "Task 1"

    def test_repository_get_all_filter_by_priority(
        self, repository: TaskRepository
    ) -> None:
        """Verify filtering by priority works correctly."""
        repository.create(
            TaskCreate(title="Low task", priority=TaskPriority.LOW)
        )
        repository.create(
            TaskCreate(title="High task", priority=TaskPriority.HIGH)
        )

        high_tasks = repository.get_all(priority=TaskPriority.HIGH)
        assert len(high_tasks) == 1
        assert high_tasks[0].title == "High task"

    def test_repository_get_all_filter_by_status_and_priority(
        self, repository: TaskRepository
    ) -> None:
        """Verify combined status and priority filtering works."""
        repository.create(
            TaskCreate(title="Low pending", priority=TaskPriority.LOW)
        )
        repository.create(
            TaskCreate(title="High pending", priority=TaskPriority.HIGH)
        )

        results = repository.get_all(
            status=TaskStatus.PENDING, priority=TaskPriority.HIGH
        )
        assert len(results) == 1
        assert results[0].title == "High pending"

    def test_repository_get_all_filter_no_matches_returns_empty(
        self, repository: TaskRepository
    ) -> None:
        """Verify empty list when filters match nothing."""
        repository.create(
            TaskCreate(title="Task", priority=TaskPriority.LOW)
        )
        results = repository.get_all(status=TaskStatus.COMPLETED)
        assert results == []


class TestUpdate:
    """Tests for repository update operation."""

    def test_repository_update_modifies_fields(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify specified fields are updated."""
        created = repository.create(sample_task_data)
        updated = repository.update(
            created.id, TaskUpdate(title="Updated Title")
        )
        assert updated is not None
        assert updated.title == "Updated Title"
        assert updated.description == created.description  # unchanged

    def test_repository_update_sets_updated_timestamp(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify updated_at is refreshed on update."""
        created = repository.create(sample_task_data)
        original_updated_at = created.updated_at
        updated = repository.update(
            created.id, TaskUpdate(title="New Title")
        )
        assert updated is not None
        assert updated.updated_at >= original_updated_at

    def test_repository_update_returns_none_when_not_found(
        self, repository: TaskRepository
    ) -> None:
        """Verify None is returned when updating a non-existent task."""
        result = repository.update(uuid4(), TaskUpdate(title="Nothing"))
        assert result is None


class TestDelete:
    """Tests for repository delete operation."""

    def test_repository_delete_removes_task(
        self, repository: TaskRepository, sample_task_data: TaskCreate
    ) -> None:
        """Verify task is removed from the store."""
        created = repository.create(sample_task_data)
        deleted = repository.delete(created.id)
        assert deleted is True
        assert repository.get_by_id(created.id) is None

    def test_repository_delete_returns_false_when_not_found(
        self, repository: TaskRepository
    ) -> None:
        """Verify False is returned when deleting a non-existent task."""
        result = repository.delete(uuid4())
        assert result is False
