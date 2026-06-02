/**
 * Unit tests for task repository.
 *
 * Ported from windsurf/tests/unit/test_repository.py.
 * Spec Reference: TASK-002 - Implement Task Repository
 */

import { v4 as uuidv4 } from "uuid";

import { TaskCreate, TaskPriority, TaskStatus } from "../../src/models/task";
import { TaskRepository } from "../../src/repositories/taskRepository";

function makeSampleTaskData(): TaskCreate {
  return {
    title: "Test Task",
    description: "A test task description",
    priority: TaskPriority.HIGH,
  };
}

let repository: TaskRepository;

beforeEach(() => {
  repository = new TaskRepository();
});

describe("create", () => {
  it("returns a task with a generated id", () => {
    const task = repository.create(makeSampleTaskData());
    expect(task.id).toBeTruthy();
  });

  it("sets creation and update timestamps", () => {
    const task = repository.create(makeSampleTaskData());
    expect(task.created_at).toBeTruthy();
    expect(task.updated_at).toBeTruthy();
  });

  it("defaults to pending status", () => {
    const task = repository.create(makeSampleTaskData());
    expect(task.status).toBe(TaskStatus.PENDING);
  });

  it("preserves input fields", () => {
    const task = repository.create(makeSampleTaskData());
    expect(task.title).toBe("Test Task");
    expect(task.description).toBe("A test task description");
    expect(task.priority).toBe(TaskPriority.HIGH);
  });

  it("generates unique ids", () => {
    const task1 = repository.create({ title: "Task 1", priority: TaskPriority.LOW });
    const task2 = repository.create({ title: "Task 2", priority: TaskPriority.LOW });
    expect(task1.id).not.toBe(task2.id);
  });
});

describe("getById", () => {
  it("returns a stored task", () => {
    const created = repository.create(makeSampleTaskData());
    const retrieved = repository.getById(created.id);
    expect(retrieved).toBeDefined();
    expect(retrieved?.id).toBe(created.id);
    expect(retrieved?.title).toBe(created.title);
  });

  it("returns undefined when not found", () => {
    expect(repository.getById(uuidv4())).toBeUndefined();
  });
});

describe("getAll", () => {
  it("returns all stored tasks", () => {
    repository.create({ title: "Task 1", priority: TaskPriority.LOW });
    repository.create({ title: "Task 2", priority: TaskPriority.HIGH });
    expect(repository.getAll()).toHaveLength(2);
  });

  it("returns empty list when store is empty", () => {
    expect(repository.getAll()).toEqual([]);
  });

  it("filters by status", () => {
    repository.create({ title: "Task 1", priority: TaskPriority.LOW });
    const task2 = repository.create({ title: "Task 2", priority: TaskPriority.HIGH });
    repository.update(task2.id, { status: TaskStatus.IN_PROGRESS });

    const pending = repository.getAll({ status: TaskStatus.PENDING });
    expect(pending).toHaveLength(1);
    expect(pending[0].title).toBe("Task 1");
  });

  it("filters by priority", () => {
    repository.create({ title: "Low task", priority: TaskPriority.LOW });
    repository.create({ title: "High task", priority: TaskPriority.HIGH });

    const high = repository.getAll({ priority: TaskPriority.HIGH });
    expect(high).toHaveLength(1);
    expect(high[0].title).toBe("High task");
  });

  it("filters by status and priority combined", () => {
    repository.create({ title: "Low pending", priority: TaskPriority.LOW });
    repository.create({ title: "High pending", priority: TaskPriority.HIGH });

    const results = repository.getAll({
      status: TaskStatus.PENDING,
      priority: TaskPriority.HIGH,
    });
    expect(results).toHaveLength(1);
    expect(results[0].title).toBe("High pending");
  });

  it("returns empty list when filters match nothing", () => {
    repository.create({ title: "Task", priority: TaskPriority.LOW });
    expect(repository.getAll({ status: TaskStatus.COMPLETED })).toEqual([]);
  });
});

describe("update", () => {
  it("modifies specified fields and leaves others unchanged", () => {
    const created = repository.create(makeSampleTaskData());
    const updated = repository.update(created.id, { title: "Updated Title" });
    expect(updated).toBeDefined();
    expect(updated?.title).toBe("Updated Title");
    expect(updated?.description).toBe(created.description);
  });

  it("refreshes updated_at", () => {
    const created = repository.create(makeSampleTaskData());
    const originalUpdatedAt = created.updated_at;
    const updated = repository.update(created.id, { title: "New Title" });
    expect(updated).toBeDefined();
    expect(
      new Date(updated!.updated_at).getTime()
    ).toBeGreaterThanOrEqual(new Date(originalUpdatedAt).getTime());
  });

  it("returns undefined when updating a non-existent task", () => {
    expect(repository.update(uuidv4(), { title: "Nothing" })).toBeUndefined();
  });
});

describe("delete", () => {
  it("removes the task", () => {
    const created = repository.create(makeSampleTaskData());
    expect(repository.delete(created.id)).toBe(true);
    expect(repository.getById(created.id)).toBeUndefined();
  });

  it("returns false when deleting a non-existent task", () => {
    expect(repository.delete(uuidv4())).toBe(false);
  });
});
