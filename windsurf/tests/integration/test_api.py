"""Integration tests for the Task Tracker API.

Spec Reference: TASK-004, TASK-006 — API Router and Filtering
Tests verify HTTP endpoints, status codes, and response formats.
"""

import pytest
from fastapi.testclient import TestClient

from src.api.tasks import reset_service
from src.main import app


@pytest.fixture(autouse=True)
def clean_state() -> None:
    """Reset the service state before each test."""
    reset_service()


@pytest.fixture
def client() -> TestClient:
    """Create a test client for the FastAPI app."""
    return TestClient(app)


@pytest.fixture
def sample_task(client: TestClient) -> dict:
    """Create a sample task and return the response data."""
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "Test Task",
            "description": "A test task",
            "priority": "high",
        },
    )
    return response.json()


class TestCreateTask:
    """Tests for POST /api/v1/tasks."""

    def test_api_create_task_returns_201(
        self, client: TestClient
    ) -> None:
        """Verify successful task creation returns 201."""
        response = client.post(
            "/api/v1/tasks",
            json={"title": "New Task", "priority": "medium"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "New Task"
        assert data["priority"] == "medium"
        assert data["status"] == "pending"
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_api_create_task_with_description(
        self, client: TestClient
    ) -> None:
        """Verify task creation with optional description."""
        response = client.post(
            "/api/v1/tasks",
            json={
                "title": "Task with desc",
                "description": "Some details",
                "priority": "low",
            },
        )
        assert response.status_code == 201
        assert response.json()["description"] == "Some details"

    def test_api_create_task_with_invalid_data_returns_422(
        self, client: TestClient
    ) -> None:
        """Verify invalid data returns 422 (FastAPI validation error)."""
        response = client.post(
            "/api/v1/tasks",
            json={"title": ""},  # missing priority, empty title
        )
        assert response.status_code == 422

    def test_api_create_task_missing_title_returns_422(
        self, client: TestClient
    ) -> None:
        """Verify missing required title returns 422."""
        response = client.post(
            "/api/v1/tasks",
            json={"priority": "high"},
        )
        assert response.status_code == 422

    def test_api_create_task_invalid_priority_returns_422(
        self, client: TestClient
    ) -> None:
        """Verify invalid priority value returns 422."""
        response = client.post(
            "/api/v1/tasks",
            json={"title": "Task", "priority": "urgent"},
        )
        assert response.status_code == 422


class TestGetTask:
    """Tests for GET /api/v1/tasks/{task_id}."""

    def test_api_get_task_returns_200(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify existing task is returned with 200."""
        task_id = sample_task["id"]
        response = client.get(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["id"] == task_id

    def test_api_get_task_not_found_returns_404(
        self, client: TestClient
    ) -> None:
        """Verify non-existent task returns 404."""
        response = client.get(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000"
        )
        assert response.status_code == 404
        data = response.json()
        assert data["detail"]["error"] == "not_found"


class TestListTasks:
    """Tests for GET /api/v1/tasks."""

    def test_api_list_tasks_returns_200(
        self, client: TestClient
    ) -> None:
        """Verify task list returns 200 with empty list."""
        response = client.get("/api/v1/tasks")
        assert response.status_code == 200
        assert response.json() == []

    def test_api_list_tasks_returns_created_tasks(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify created tasks appear in the list."""
        response = client.get("/api/v1/tasks")
        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 1
        assert tasks[0]["id"] == sample_task["id"]

    def test_api_list_tasks_filter_by_status(
        self, client: TestClient
    ) -> None:
        """Verify status filter works via query parameter."""
        # Create two tasks
        client.post(
            "/api/v1/tasks",
            json={"title": "Task 1", "priority": "low"},
        )
        task2 = client.post(
            "/api/v1/tasks",
            json={"title": "Task 2", "priority": "high"},
        ).json()

        # Move task2 to in_progress
        client.patch(
            f"/api/v1/tasks/{task2['id']}",
            json={"status": "in_progress"},
        )

        # Filter by pending
        response = client.get("/api/v1/tasks?status=pending")
        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Task 1"

    def test_api_list_tasks_filter_by_priority(
        self, client: TestClient
    ) -> None:
        """Verify priority filter works via query parameter."""
        client.post(
            "/api/v1/tasks",
            json={"title": "Low", "priority": "low"},
        )
        client.post(
            "/api/v1/tasks",
            json={"title": "Critical", "priority": "critical"},
        )

        response = client.get("/api/v1/tasks?priority=critical")
        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Critical"

    def test_api_list_tasks_filter_no_matches(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify empty list when no tasks match filters."""
        response = client.get("/api/v1/tasks?status=completed")
        assert response.status_code == 200
        assert response.json() == []


class TestUpdateTask:
    """Tests for PATCH /api/v1/tasks/{task_id}."""

    def test_api_update_task_returns_200(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify successful update returns 200 with updated data."""
        task_id = sample_task["id"]
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"title": "Updated Title"},
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated Title"

    def test_api_update_task_not_found_returns_404(
        self, client: TestClient
    ) -> None:
        """Verify updating non-existent task returns 404."""
        response = client.patch(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000",
            json={"title": "Nothing"},
        )
        assert response.status_code == 404

    def test_api_update_task_invalid_status_transition_returns_400(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify invalid status transition returns 400."""
        task_id = sample_task["id"]
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"status": "completed"},  # pending → completed is invalid
        )
        assert response.status_code == 400
        data = response.json()
        assert data["detail"]["error"] == "invalid_status_transition"

    def test_api_update_task_valid_status_transition(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify valid status transition succeeds."""
        task_id = sample_task["id"]
        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"status": "in_progress"},
        )
        assert response.status_code == 200
        assert response.json()["status"] == "in_progress"


class TestDeleteTask:
    """Tests for DELETE /api/v1/tasks/{task_id}."""

    def test_api_delete_task_returns_204(
        self, client: TestClient, sample_task: dict
    ) -> None:
        """Verify successful deletion returns 204."""
        task_id = sample_task["id"]
        response = client.delete(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 204

        # Verify task is gone
        get_response = client.get(f"/api/v1/tasks/{task_id}")
        assert get_response.status_code == 404

    def test_api_delete_task_not_found_returns_404(
        self, client: TestClient
    ) -> None:
        """Verify deleting non-existent task returns 404."""
        response = client.delete(
            "/api/v1/tasks/00000000-0000-0000-0000-000000000000"
        )
        assert response.status_code == 404


class TestHealthCheck:
    """Tests for the health check endpoint."""

    def test_health_check_returns_healthy(
        self, client: TestClient
    ) -> None:
        """Verify health endpoint returns healthy status."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
