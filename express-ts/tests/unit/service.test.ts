/**
 * Unit tests for task service.
 *
 * Ported from windsurf/tests/unit/test_service.py.
 * Spec Reference: TASK-003, TASK-005 - Task Service and Status Transitions
 */

import { v4 as uuidv4 } from "uuid";

import { TaskCreate, TaskPriority, TaskStatus } from "../../src/models/task";
import { TaskRepository } from "../../src/repositories/taskRepository";
import {
  InvalidStatusTransitionError,
  TaskNotFoundError,
  TaskService,
} from "../../src/services/taskService";

function makeSampleTaskData(): TaskCreate {
  return {
    title: "Test Task",
    description: "A test task",
    priority: TaskPriority.MEDIUM,
  };
}

let service: TaskService;

beforeEach(() => {
  service = new TaskService(new TaskRepository());
});

describe("createTask", () => {
  it("returns a task with correct data", () => {
    const task = service.createTask(makeSampleTaskData());
    expect(task.title).toBe("Test Task");
    expect(task.priority).toBe(TaskPriority.MEDIUM);
    expect(task.status).toBe(TaskStatus.PENDING);
    expect(task.id).toBeTruthy();
  });
});

describe("getTask", () => {
  it("returns an existing task", () => {
    const created = service.createTask(makeSampleTaskData());
    expect(service.getTask(created.id).id).toBe(created.id);
  });

  it("throws TaskNotFoundError for a non-existent id", () => {
    expect(() => service.getTask(uuidv4())).toThrow(TaskNotFoundError);
  });
});

describe("listTasks", () => {
  it("returns all tasks when no filters applied", () => {
    service.createTask({ title: "Task 1", priority: TaskPriority.LOW });
    service.createTask({ title: "Task 2", priority: TaskPriority.HIGH });
    expect(service.listTasks()).toHaveLength(2);
  });

  it("passes filters through to the repository", () => {
    service.createTask({ title: "Low", priority: TaskPriority.LOW });
    service.createTask({ title: "High", priority: TaskPriority.HIGH });
    const tasks = service.listTasks({ priority: TaskPriority.HIGH });
    expect(tasks).toHaveLength(1);
    expect(tasks[0].title).toBe("High");
  });
});

describe("updateTask", () => {
  it("modifies the task correctly", () => {
    const created = service.createTask(makeSampleTaskData());
    const updated = service.updateTask(created.id, { title: "Updated" });
    expect(updated.title).toBe("Updated");
  });

  it("throws TaskNotFoundError for a non-existent task", () => {
    expect(() => service.updateTask(uuidv4(), { title: "Nothing" })).toThrow(
      TaskNotFoundError
    );
  });
});

describe("deleteTask", () => {
  it("removes the task", () => {
    const created = service.createTask(makeSampleTaskData());
    service.deleteTask(created.id);
    expect(() => service.getTask(created.id)).toThrow(TaskNotFoundError);
  });

  it("throws TaskNotFoundError for a non-existent task", () => {
    expect(() => service.deleteTask(uuidv4())).toThrow(TaskNotFoundError);
  });
});

describe("status transitions", () => {
  it("allows pending -> in_progress", () => {
    const task = service.createTask(makeSampleTaskData());
    const updated = service.updateTask(task.id, {
      status: TaskStatus.IN_PROGRESS,
    });
    expect(updated.status).toBe(TaskStatus.IN_PROGRESS);
  });

  it("allows pending -> cancelled", () => {
    const task = service.createTask(makeSampleTaskData());
    const updated = service.updateTask(task.id, {
      status: TaskStatus.CANCELLED,
    });
    expect(updated.status).toBe(TaskStatus.CANCELLED);
  });

  it("allows in_progress -> completed", () => {
    const task = service.createTask(makeSampleTaskData());
    service.updateTask(task.id, { status: TaskStatus.IN_PROGRESS });
    const updated = service.updateTask(task.id, {
      status: TaskStatus.COMPLETED,
    });
    expect(updated.status).toBe(TaskStatus.COMPLETED);
  });

  it("allows in_progress -> cancelled", () => {
    const task = service.createTask(makeSampleTaskData());
    service.updateTask(task.id, { status: TaskStatus.IN_PROGRESS });
    const updated = service.updateTask(task.id, {
      status: TaskStatus.CANCELLED,
    });
    expect(updated.status).toBe(TaskStatus.CANCELLED);
  });

  it("rejects transitions out of completed", () => {
    const task = service.createTask(makeSampleTaskData());
    service.updateTask(task.id, { status: TaskStatus.IN_PROGRESS });
    service.updateTask(task.id, { status: TaskStatus.COMPLETED });

    let caught: unknown;
    try {
      service.updateTask(task.id, { status: TaskStatus.PENDING });
    } catch (err) {
      caught = err;
    }
    expect(caught).toBeInstanceOf(InvalidStatusTransitionError);
    const error = caught as InvalidStatusTransitionError;
    expect(error.currentStatus).toBe(TaskStatus.COMPLETED);
    expect(error.allowedTransitions).toEqual([]);
  });

  it("rejects transitions out of cancelled", () => {
    const task = service.createTask(makeSampleTaskData());
    service.updateTask(task.id, { status: TaskStatus.CANCELLED });

    let caught: unknown;
    try {
      service.updateTask(task.id, { status: TaskStatus.PENDING });
    } catch (err) {
      caught = err;
    }
    expect(caught).toBeInstanceOf(InvalidStatusTransitionError);
    expect((caught as InvalidStatusTransitionError).currentStatus).toBe(
      TaskStatus.CANCELLED
    );
  });

  it("allows same-status transition (no-op)", () => {
    const task = service.createTask(makeSampleTaskData());
    const updated = service.updateTask(task.id, {
      status: TaskStatus.PENDING,
    });
    expect(updated.status).toBe(TaskStatus.PENDING);
  });

  it("rejects pending -> completed", () => {
    const task = service.createTask(makeSampleTaskData());
    expect(() =>
      service.updateTask(task.id, { status: TaskStatus.COMPLETED })
    ).toThrow(InvalidStatusTransitionError);
  });
});
