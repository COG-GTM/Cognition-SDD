"""Task data models.

Defines the core data structures for the Task Tracker API including
enums for status and priority, and Pydantic models for validation.

Spec Reference: specs/example-task-tracker-api/design.md — Data Models section
"""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


class TaskStatus(str, Enum):
    """Valid task statuses.

    Spec Reference: REQ-006 — Status Transition Rules
    """

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskPriority(str, Enum):
    """Valid task priority levels.

    Spec Reference: REQ-001 — Task priority must be one of these values
    """

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TaskCreate(BaseModel):
    """Schema for creating a new task.

    Spec Reference: REQ-001, REQ-NF-001

    Args:
        title: Task title, 1-200 characters (required)
        description: Task description, max 2000 characters (optional)
        priority: Task priority level (required)
    """

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    priority: TaskPriority

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: str) -> str:
        """Validate that title is not just whitespace."""
        if not v.strip():
            raise ValueError("Title must not be blank")
        return v.strip()


class TaskUpdate(BaseModel):
    """Schema for updating an existing task.

    All fields are optional to support partial updates.

    Spec Reference: REQ-004

    Args:
        title: Updated task title (optional)
        description: Updated task description (optional)
        status: Updated task status (optional, subject to transition rules)
        priority: Updated task priority (optional)
    """

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, v: Optional[str]) -> Optional[str]:
        """Validate that title is not just whitespace when provided."""
        if v is not None and not v.strip():
            raise ValueError("Title must not be blank")
        return v.strip() if v is not None else v


class Task(BaseModel):
    """Complete task representation.

    Spec Reference: REQ-NF-002 — API Response Format

    Args:
        id: Unique task identifier (UUID)
        title: Task title
        description: Task description (may be None)
        status: Current task status
        priority: Task priority level
        created_at: Timestamp when the task was created
        updated_at: Timestamp of the last update
    """

    id: UUID = Field(default_factory=uuid4)
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING
    priority: TaskPriority
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
