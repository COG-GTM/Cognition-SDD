/**
 * Unit tests for task data models (Zod schemas).
 *
 * Ported from windsurf/tests/unit/test_models.py.
 * Spec Reference: TASK-001 - Define Data Models and Enums
 */

import {
  TaskPriority,
  TaskStatus,
  taskCreateSchema,
  taskPrioritySchema,
  taskStatusSchema,
  taskUpdateSchema,
} from "../../src/models/task";

describe("TaskStatus enum", () => {
  it("has all four values as defined in the spec", () => {
    expect(TaskStatus.PENDING).toBe("pending");
    expect(TaskStatus.IN_PROGRESS).toBe("in_progress");
    expect(TaskStatus.COMPLETED).toBe("completed");
    expect(TaskStatus.CANCELLED).toBe("cancelled");
  });

  it("has exactly four values", () => {
    expect(taskStatusSchema.options).toHaveLength(4);
  });
});

describe("TaskPriority enum", () => {
  it("has all four values as defined in the spec", () => {
    expect(TaskPriority.LOW).toBe("low");
    expect(TaskPriority.MEDIUM).toBe("medium");
    expect(TaskPriority.HIGH).toBe("high");
    expect(TaskPriority.CRITICAL).toBe("critical");
  });

  it("has exactly four values", () => {
    expect(taskPrioritySchema.options).toHaveLength(4);
  });
});

describe("TaskCreate schema", () => {
  it("parses valid data", () => {
    const task = taskCreateSchema.parse({
      title: "Build feature",
      description: "Implement the new feature",
      priority: TaskPriority.HIGH,
    });
    expect(task.title).toBe("Build feature");
    expect(task.description).toBe("Implement the new feature");
    expect(task.priority).toBe(TaskPriority.HIGH);
  });

  it("parses minimal data (only required fields)", () => {
    const task = taskCreateSchema.parse({
      title: "Minimal task",
      priority: TaskPriority.LOW,
    });
    expect(task.title).toBe("Minimal task");
    expect(task.description).toBeUndefined();
    expect(task.priority).toBe(TaskPriority.LOW);
  });

  it("requires title", () => {
    const result = taskCreateSchema.safeParse({ priority: TaskPriority.MEDIUM });
    expect(result.success).toBe(false);
    if (!result.success) {
      expect(JSON.stringify(result.error.issues)).toContain("title");
    }
  });

  it("requires priority", () => {
    const result = taskCreateSchema.safeParse({ title: "Test task" });
    expect(result.success).toBe(false);
    if (!result.success) {
      expect(JSON.stringify(result.error.issues)).toContain("priority");
    }
  });

  it("rejects empty title", () => {
    expect(
      taskCreateSchema.safeParse({ title: "", priority: TaskPriority.LOW })
        .success
    ).toBe(false);
  });

  it("rejects whitespace-only title", () => {
    expect(
      taskCreateSchema.safeParse({ title: "   ", priority: TaskPriority.LOW })
        .success
    ).toBe(false);
  });

  it("rejects title over 200 chars", () => {
    expect(
      taskCreateSchema.safeParse({
        title: "x".repeat(201),
        priority: TaskPriority.LOW,
      }).success
    ).toBe(false);
  });

  it("accepts title at exactly 200 chars", () => {
    const task = taskCreateSchema.parse({
      title: "x".repeat(200),
      priority: TaskPriority.LOW,
    });
    expect(task.title).toHaveLength(200);
  });

  it("rejects description over 2000 chars", () => {
    expect(
      taskCreateSchema.safeParse({
        title: "Test",
        description: "x".repeat(2001),
        priority: TaskPriority.LOW,
      }).success
    ).toBe(false);
  });

  it("accepts description at exactly 2000 chars", () => {
    const task = taskCreateSchema.parse({
      title: "Test",
      description: "x".repeat(2000),
      priority: TaskPriority.LOW,
    });
    expect(task.description).toHaveLength(2000);
  });

  it("rejects invalid priority", () => {
    expect(
      taskCreateSchema.safeParse({ title: "Test", priority: "urgent" }).success
    ).toBe(false);
  });
});

describe("TaskUpdate schema", () => {
  it("allows partial (all optional) fields", () => {
    const update = taskUpdateSchema.parse({});
    expect(update.title).toBeUndefined();
    expect(update.description).toBeUndefined();
    expect(update.status).toBeUndefined();
    expect(update.priority).toBeUndefined();
  });

  it("accepts title only", () => {
    const update = taskUpdateSchema.parse({ title: "New title" });
    expect(update.title).toBe("New title");
    expect(update.status).toBeUndefined();
  });

  it("accepts status only", () => {
    const update = taskUpdateSchema.parse({ status: TaskStatus.IN_PROGRESS });
    expect(update.status).toBe(TaskStatus.IN_PROGRESS);
    expect(update.title).toBeUndefined();
  });

  it("rejects empty title", () => {
    expect(taskUpdateSchema.safeParse({ title: "" }).success).toBe(false);
  });

  it("rejects title over 200 chars", () => {
    expect(
      taskUpdateSchema.safeParse({ title: "x".repeat(201) }).success
    ).toBe(false);
  });
});
