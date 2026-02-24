"""Unit tests for task data models.

Spec Reference: TASK-001 — Define Data Models and Enums
Tests verify Pydantic model validation, enum values, and constraint enforcement.
"""

import pytest
from pydantic import ValidationError

from src.models.task import Task, TaskCreate, TaskPriority, TaskStatus, TaskUpdate


class TestTaskStatusEnum:
    """Tests for TaskStatus enum values."""

    def test_task_status_enum_has_all_values(self) -> None:
        """Verify all four status values exist as defined in the spec."""
        assert TaskStatus.PENDING == "pending"
        assert TaskStatus.IN_PROGRESS == "in_progress"
        assert TaskStatus.COMPLETED == "completed"
        assert TaskStatus.CANCELLED == "cancelled"

    def test_task_status_enum_has_exactly_four_values(self) -> None:
        """Verify no extra status values have been added."""
        assert len(TaskStatus) == 4


class TestTaskPriorityEnum:
    """Tests for TaskPriority enum values."""

    def test_task_priority_enum_has_all_values(self) -> None:
        """Verify all four priority values exist as defined in the spec."""
        assert TaskPriority.LOW == "low"
        assert TaskPriority.MEDIUM == "medium"
        assert TaskPriority.HIGH == "high"
        assert TaskPriority.CRITICAL == "critical"

    def test_task_priority_enum_has_exactly_four_values(self) -> None:
        """Verify no extra priority values have been added."""
        assert len(TaskPriority) == 4


class TestTaskCreate:
    """Tests for TaskCreate validation schema."""

    def test_task_create_with_valid_data(self) -> None:
        """Verify a task can be created with all valid fields."""
        task = TaskCreate(
            title="Build feature",
            description="Implement the new feature",
            priority=TaskPriority.HIGH,
        )
        assert task.title == "Build feature"
        assert task.description == "Implement the new feature"
        assert task.priority == TaskPriority.HIGH

    def test_task_create_with_minimal_data(self) -> None:
        """Verify a task can be created with only required fields."""
        task = TaskCreate(title="Minimal task", priority=TaskPriority.LOW)
        assert task.title == "Minimal task"
        assert task.description is None
        assert task.priority == TaskPriority.LOW

    def test_task_create_requires_title(self) -> None:
        """Verify that title is a required field."""
        with pytest.raises(ValidationError) as exc_info:
            TaskCreate(priority=TaskPriority.MEDIUM)  # type: ignore[call-arg]
        assert "title" in str(exc_info.value)

    def test_task_create_requires_priority(self) -> None:
        """Verify that priority is a required field."""
        with pytest.raises(ValidationError) as exc_info:
            TaskCreate(title="Test task")  # type: ignore[call-arg]
        assert "priority" in str(exc_info.value)

    def test_task_create_rejects_empty_title(self) -> None:
        """Verify that an empty string title is rejected."""
        with pytest.raises(ValidationError):
            TaskCreate(title="", priority=TaskPriority.LOW)

    def test_task_create_rejects_whitespace_only_title(self) -> None:
        """Verify that a whitespace-only title is rejected."""
        with pytest.raises(ValidationError):
            TaskCreate(title="   ", priority=TaskPriority.LOW)

    def test_task_create_rejects_title_over_200_chars(self) -> None:
        """Verify that titles exceeding 200 characters are rejected."""
        with pytest.raises(ValidationError):
            TaskCreate(title="x" * 201, priority=TaskPriority.LOW)

    def test_task_create_accepts_title_at_200_chars(self) -> None:
        """Verify that a title of exactly 200 characters is accepted."""
        task = TaskCreate(title="x" * 200, priority=TaskPriority.LOW)
        assert len(task.title) == 200

    def test_task_create_rejects_description_over_2000_chars(self) -> None:
        """Verify that descriptions exceeding 2000 characters are rejected."""
        with pytest.raises(ValidationError):
            TaskCreate(
                title="Test",
                description="x" * 2001,
                priority=TaskPriority.LOW,
            )

    def test_task_create_accepts_description_at_2000_chars(self) -> None:
        """Verify that a description of exactly 2000 characters is accepted."""
        task = TaskCreate(
            title="Test",
            description="x" * 2000,
            priority=TaskPriority.LOW,
        )
        assert len(task.description) == 2000  # type: ignore[arg-type]

    def test_task_create_rejects_invalid_priority(self) -> None:
        """Verify that invalid priority values are rejected."""
        with pytest.raises(ValidationError):
            TaskCreate(title="Test", priority="urgent")  # type: ignore[arg-type]


class TestTaskUpdate:
    """Tests for TaskUpdate validation schema."""

    def test_task_update_allows_partial_fields(self) -> None:
        """Verify that all fields are optional for updates."""
        update = TaskUpdate()
        assert update.title is None
        assert update.description is None
        assert update.status is None
        assert update.priority is None

    def test_task_update_accepts_title_only(self) -> None:
        """Verify that only title can be updated."""
        update = TaskUpdate(title="New title")
        assert update.title == "New title"
        assert update.status is None

    def test_task_update_accepts_status_only(self) -> None:
        """Verify that only status can be updated."""
        update = TaskUpdate(status=TaskStatus.IN_PROGRESS)
        assert update.status == TaskStatus.IN_PROGRESS
        assert update.title is None

    def test_task_update_rejects_empty_title(self) -> None:
        """Verify that empty title is rejected on update too."""
        with pytest.raises(ValidationError):
            TaskUpdate(title="")

    def test_task_update_rejects_title_over_200_chars(self) -> None:
        """Verify title length constraint on update."""
        with pytest.raises(ValidationError):
            TaskUpdate(title="x" * 201)


class TestTask:
    """Tests for the complete Task model."""

    def test_task_has_default_pending_status(self) -> None:
        """Verify that new tasks default to pending status."""
        task = Task(title="Test", priority=TaskPriority.LOW)
        assert task.status == TaskStatus.PENDING

    def test_task_generates_uuid(self) -> None:
        """Verify that tasks get auto-generated UUIDs."""
        task = Task(title="Test", priority=TaskPriority.LOW)
        assert task.id is not None

    def test_task_sets_timestamps(self) -> None:
        """Verify that tasks get auto-generated timestamps."""
        task = Task(title="Test", priority=TaskPriority.LOW)
        assert task.created_at is not None
        assert task.updated_at is not None
