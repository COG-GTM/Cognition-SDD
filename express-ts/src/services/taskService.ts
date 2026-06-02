/**
 * Task service containing business logic.
 *
 * Handles validation, status transition enforcement, and delegates data
 * operations to the repository layer.
 *
 * Ported from windsurf/src/services/task_service.py.
 * Spec Reference: windsurf/specs/example-task-tracker-api/design.md - Component 2
 */

import {
  Task,
  TaskCreate,
  TaskPriority,
  TaskStatus,
  TaskUpdate,
} from "../models/task";
import { TaskRepository } from "../repositories/taskRepository";

/**
 * Raised when a task cannot be found by ID.
 * Spec Reference: REQ-002, REQ-004, REQ-005
 */
export class TaskNotFoundError extends Error {
  readonly taskId: string;

  constructor(taskId: string) {
    super(`Task not found: ${taskId}`);
    this.name = "TaskNotFoundError";
    this.taskId = taskId;
    Object.setPrototypeOf(this, TaskNotFoundError.prototype);
  }
}

/**
 * Raised when an invalid status transition is attempted.
 * Spec Reference: REQ-006
 */
export class InvalidStatusTransitionError extends Error {
  readonly currentStatus: TaskStatus;
  readonly requestedStatus: TaskStatus;
  readonly allowedTransitions: TaskStatus[];

  constructor(
    currentStatus: TaskStatus,
    requestedStatus: TaskStatus,
    allowedTransitions: TaskStatus[]
  ) {
    const allowedStr = allowedTransitions.join(", ");
    super(
      `Cannot transition from '${currentStatus}' to '${requestedStatus}'. ` +
        `Allowed transitions: [${allowedStr}]`
    );
    this.name = "InvalidStatusTransitionError";
    this.currentStatus = currentStatus;
    this.requestedStatus = requestedStatus;
    this.allowedTransitions = allowedTransitions;
    Object.setPrototypeOf(this, InvalidStatusTransitionError.prototype);
  }
}

/**
 * Valid status transitions as defined in the design spec.
 */
export const VALID_TRANSITIONS: Record<TaskStatus, TaskStatus[]> = {
  [TaskStatus.PENDING]: [TaskStatus.IN_PROGRESS, TaskStatus.CANCELLED],
  [TaskStatus.IN_PROGRESS]: [TaskStatus.COMPLETED, TaskStatus.CANCELLED],
  [TaskStatus.COMPLETED]: [],
  [TaskStatus.CANCELLED]: [],
};

/**
 * Business logic layer for task operations. Coordinates between the API
 * layer and the repository, enforcing business rules including status
 * transition validation.
 */
export class TaskService {
  private readonly repository: TaskRepository;

  constructor(repository: TaskRepository) {
    this.repository = repository;
  }

  /**
   * Create a new task.
   * Spec Reference: REQ-001
   */
  createTask(taskData: TaskCreate): Task {
    return this.repository.create(taskData);
  }

  /**
   * Retrieve a task by ID.
   * Spec Reference: REQ-002
   * @throws {TaskNotFoundError} If no task exists with the given ID.
   */
  getTask(taskId: string): Task {
    const task = this.repository.getById(taskId);
    if (task === undefined) {
      throw new TaskNotFoundError(taskId);
    }
    return task;
  }

  /**
   * List all tasks with optional filters.
   * Spec Reference: REQ-003
   */
  listTasks(filters: { status?: TaskStatus; priority?: TaskPriority } = {}): Task[] {
    return this.repository.getAll(filters);
  }

  /**
   * Update a task with partial data. Validates status transitions if a
   * status change is requested.
   * Spec Reference: REQ-004, REQ-006
   * @throws {TaskNotFoundError} If no task exists with the given ID.
   * @throws {InvalidStatusTransitionError} If the status transition is not allowed.
   */
  updateTask(taskId: string, updateData: TaskUpdate): Task {
    const existingTask = this.repository.getById(taskId);
    if (existingTask === undefined) {
      throw new TaskNotFoundError(taskId);
    }

    if (updateData.status !== undefined && updateData.status !== null) {
      this.validateStatusTransition(existingTask.status, updateData.status);
    }

    const updatedTask = this.repository.update(taskId, updateData);
    if (updatedTask === undefined) {
      throw new TaskNotFoundError(taskId);
    }
    return updatedTask;
  }

  /**
   * Delete a task.
   * Spec Reference: REQ-005
   * @throws {TaskNotFoundError} If no task exists with the given ID.
   */
  deleteTask(taskId: string): void {
    const deleted = this.repository.delete(taskId);
    if (!deleted) {
      throw new TaskNotFoundError(taskId);
    }
  }

  /**
   * Validate that a status transition is allowed. Same-status transitions
   * are allowed (no-op).
   * Spec Reference: REQ-006 - Status Transition Rules
   * @throws {InvalidStatusTransitionError} If the transition is not allowed.
   */
  private validateStatusTransition(
    current: TaskStatus,
    requested: TaskStatus
  ): void {
    if (current === requested) {
      return;
    }

    const allowed = VALID_TRANSITIONS[current] ?? [];
    if (!allowed.includes(requested)) {
      throw new InvalidStatusTransitionError(current, requested, allowed);
    }
  }
}
