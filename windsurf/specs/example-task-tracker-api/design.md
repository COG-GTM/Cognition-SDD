# Design: Task Tracker API

**Date**: 2026-02-24
**Author**: Engineering Team
**Status**: Approved
**Requirements Reference**: `specs/example-task-tracker-api/requirements.md`

## Architecture Overview

The Task Tracker API follows a layered architecture with clear separation of concerns:

```
Request → Router → Service → Repository → In-Memory Store
                     ↓
                  Validator
```

- **Router**: Handles HTTP concerns (request parsing, response formatting, status codes)
- **Service**: Contains business logic (validation, status transitions)
- **Repository**: Abstracts data access (CRUD operations on the store)
- **Models**: Pydantic models for type safety and validation

## Components

### Component 1: API Router (`src/api/tasks.py`)

- **Purpose**: Defines HTTP endpoints and maps them to service calls
- **Requirements Addressed**: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005
- **Technology**: FastAPI APIRouter

### Component 2: Task Service (`src/services/task_service.py`)

- **Purpose**: Business logic for task operations including validation and status transition enforcement
- **Requirements Addressed**: REQ-001, REQ-004, REQ-006, REQ-NF-001
- **Technology**: Python

### Component 3: Task Repository (`src/repositories/task_repository.py`)

- **Purpose**: Data access layer providing CRUD operations on the task store
- **Requirements Addressed**: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005

### Component 4: Models (`src/models/task.py`)

- **Purpose**: Data structures for tasks, including Pydantic models for validation
- **Requirements Addressed**: REQ-NF-001, REQ-NF-002

## Data Models

### Task

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| id | string (UUID) | Yes | Unique identifier | Auto-generated on creation |
| title | string | Yes | Task title | 1-200 characters |
| description | string | No | Task description | Max 2000 characters |
| status | TaskStatus enum | Yes | Current task status | Default: "pending" |
| priority | TaskPriority enum | Yes | Task priority level | Must be provided on creation |
| created_at | datetime (ISO 8601) | Yes | Creation timestamp | Auto-set on creation |
| updated_at | datetime (ISO 8601) | Yes | Last update timestamp | Auto-set on every update |

### TaskStatus Enum

| Value | Description |
|-------|-------------|
| pending | Task created but not started |
| in_progress | Task actively being worked on |
| completed | Task finished successfully |
| cancelled | Task cancelled |

### TaskPriority Enum

| Value | Description |
|-------|-------------|
| low | Low priority |
| medium | Medium priority |
| high | High priority |
| critical | Critical priority |

### Status Transition Rules

```
pending → in_progress ✓
pending → cancelled ✓
in_progress → completed ✓
in_progress → cancelled ✓
completed → (any) ✗
cancelled → (any) ✗
```

**Requirements Addressed**: REQ-006

## API Contracts

### Tasks

#### Create Task

- **Method**: POST
- **Path**: `/api/v1/tasks`
- **Requirements Addressed**: REQ-001
- **Request Body**:
```json
{
  "title": "string (1-200 chars, required)",
  "description": "string (max 2000 chars, optional)",
  "priority": "low | medium | high | critical (required)"
}
```
- **Response** (201):
```json
{
  "id": "uuid-string",
  "title": "string",
  "description": "string | null",
  "status": "pending",
  "priority": "string",
  "created_at": "2026-02-24T12:00:00Z",
  "updated_at": "2026-02-24T12:00:00Z"
}
```
- **Error Responses**:
  - 400: Validation error (missing/invalid fields)

#### Get Task

- **Method**: GET
- **Path**: `/api/v1/tasks/{task_id}`
- **Requirements Addressed**: REQ-002
- **Response** (200):
```json
{
  "id": "uuid-string",
  "title": "string",
  "description": "string | null",
  "status": "string",
  "priority": "string",
  "created_at": "2026-02-24T12:00:00Z",
  "updated_at": "2026-02-24T12:00:00Z"
}
```
- **Error Responses**:
  - 404: Task not found

#### List Tasks

- **Method**: GET
- **Path**: `/api/v1/tasks`
- **Requirements Addressed**: REQ-003
- **Query Parameters**:
  - `status` (optional): Filter by status
  - `priority` (optional): Filter by priority
- **Response** (200):
```json
[
  {
    "id": "uuid-string",
    "title": "string",
    "description": "string | null",
    "status": "string",
    "priority": "string",
    "created_at": "2026-02-24T12:00:00Z",
    "updated_at": "2026-02-24T12:00:00Z"
  }
]
```

#### Update Task

- **Method**: PATCH
- **Path**: `/api/v1/tasks/{task_id}`
- **Requirements Addressed**: REQ-004, REQ-006
- **Request Body** (all fields optional):
```json
{
  "title": "string (1-200 chars)",
  "description": "string (max 2000 chars)",
  "status": "pending | in_progress | completed | cancelled",
  "priority": "low | medium | high | critical"
}
```
- **Response** (200): Updated task object
- **Error Responses**:
  - 400: Validation error or invalid status transition
  - 404: Task not found

#### Delete Task

- **Method**: DELETE
- **Path**: `/api/v1/tasks/{task_id}`
- **Requirements Addressed**: REQ-005
- **Response**: 204 No Content
- **Error Responses**:
  - 404: Task not found

## Error Response Format

All error responses follow this structure (REQ-NF-002):

```json
{
  "detail": {
    "error": "string — error type",
    "message": "string — human-readable description",
    "fields": {
      "field_name": "string — field-specific error message"
    }
  }
}
```

## Traceability Matrix

| Requirement | Design Component | API Endpoint |
|------------|-----------------|-------------|
| REQ-001 | Router, Service, Repository, Models | POST /api/v1/tasks |
| REQ-002 | Router, Repository | GET /api/v1/tasks/{id} |
| REQ-003 | Router, Repository | GET /api/v1/tasks |
| REQ-004 | Router, Service, Repository | PATCH /api/v1/tasks/{id} |
| REQ-005 | Router, Repository | DELETE /api/v1/tasks/{id} |
| REQ-006 | Service | PATCH /api/v1/tasks/{id} (status field) |
| REQ-NF-001 | Models, Service | All endpoints |
| REQ-NF-002 | Router, Models | All endpoints |

---

**Approval**:
- [x] Tech Lead approved
- [x] Security review completed
- Date approved: 2026-02-24
