/**
 * Task repository for in-memory data storage.
 *
 * Provides CRUD operations on tasks using a Map-based in-memory store.
 * This abstraction allows swapping the storage backend without changing
 * the service or API layers.
 *
 * Ported from windsurf/src/repositories/task_repository.py.
 * Spec Reference: windsurf/specs/example-task-tracker-api/design.md - Component 3
 */

import { v4 as uuidv4 } from "uuid";

import {
  Task,
  TaskCreate,
  TaskPriority,
  TaskStatus,
  TaskUpdate,
} from "../models/task";

/**
 * In-memory task storage with CRUD operations.
 *
 * Stores tasks in a Map keyed by id. Handles ID generation and timestamp
 * management.
 */
export class TaskRepository {
  private store: Map<string, Task> = new Map();

  /**
   * Create a new task and store it. Generates a unique ID and sets
   * creation/update timestamps.
   */
  create(taskData: TaskCreate): Task {
    const now = new Date().toISOString();
    const task: Task = {
      id: uuidv4(),
      title: taskData.title,
      description: taskData.description ?? null,
      status: TaskStatus.PENDING,
      priority: taskData.priority,
      created_at: now,
      updated_at: now,
    };
    this.store.set(task.id, task);
    return task;
  }

  /**
   * Retrieve a task by its ID. Returns undefined when not found.
   */
  getById(taskId: string): Task | undefined {
    return this.store.get(taskId);
  }

  /**
   * Retrieve all tasks, optionally filtered by status and/or priority.
   */
  getAll(filters: { status?: TaskStatus; priority?: TaskPriority } = {}): Task[] {
    let tasks = Array.from(this.store.values());

    if (filters.status !== undefined) {
      tasks = tasks.filter((t) => t.status === filters.status);
    }

    if (filters.priority !== undefined) {
      tasks = tasks.filter((t) => t.priority === filters.priority);
    }

    return tasks;
  }

  /**
   * Update an existing task with partial data. Only fields that are
   * explicitly provided (not undefined/null) are modified, mirroring
   * Pydantic's `model_dump(exclude_none=True)`. The updated_at timestamp
   * is always refreshed. Returns undefined when the task is not found.
   */
  update(taskId: string, updateData: TaskUpdate): Task | undefined {
    const task = this.store.get(taskId);
    if (task === undefined) {
      return undefined;
    }

    const updated: Task = { ...task };
    if (updateData.title !== undefined && updateData.title !== null) {
      updated.title = updateData.title;
    }
    if (updateData.description !== undefined && updateData.description !== null) {
      updated.description = updateData.description;
    }
    if (updateData.status !== undefined && updateData.status !== null) {
      updated.status = updateData.status;
    }
    if (updateData.priority !== undefined && updateData.priority !== null) {
      updated.priority = updateData.priority;
    }
    updated.updated_at = new Date().toISOString();

    this.store.set(taskId, updated);
    return updated;
  }

  /**
   * Delete a task by its ID. Returns true if deleted, false if not found.
   */
  delete(taskId: string): boolean {
    return this.store.delete(taskId);
  }

  /**
   * Remove all tasks from the store. Primarily used for testing.
   */
  clear(): void {
    this.store.clear();
  }
}
