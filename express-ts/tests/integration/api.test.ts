/**
 * Integration tests for the Task Tracker API.
 *
 * Ported from windsurf/tests/integration/test_api.py.
 * Spec Reference: TASK-004, TASK-006 - API Router and Filtering
 * Tests verify HTTP endpoints, status codes, and response formats.
 */

import { Express } from "express";
import request from "supertest";

import { createApp } from "../../src/app";
import { resetService } from "../../src/api/tasks";

let app: Express;

beforeEach(() => {
  // Reset the service state before each test for clean isolation.
  resetService();
  app = createApp();
});

async function createSampleTask(): Promise<Record<string, unknown>> {
  const response = await request(app)
    .post("/api/v1/tasks")
    .send({ title: "Test Task", description: "A test task", priority: "high" });
  return response.body;
}

describe("POST /api/v1/tasks", () => {
  it("returns 201 on success", async () => {
    const response = await request(app)
      .post("/api/v1/tasks")
      .send({ title: "New Task", priority: "medium" });
    expect(response.status).toBe(201);
    expect(response.body.title).toBe("New Task");
    expect(response.body.priority).toBe("medium");
    expect(response.body.status).toBe("pending");
    expect(response.body).toHaveProperty("id");
    expect(response.body).toHaveProperty("created_at");
    expect(response.body).toHaveProperty("updated_at");
  });

  it("accepts an optional description", async () => {
    const response = await request(app).post("/api/v1/tasks").send({
      title: "Task with desc",
      description: "Some details",
      priority: "low",
    });
    expect(response.status).toBe(201);
    expect(response.body.description).toBe("Some details");
  });

  it("returns 422 for invalid data", async () => {
    const response = await request(app)
      .post("/api/v1/tasks")
      .send({ title: "" });
    expect(response.status).toBe(422);
  });

  it("returns 422 when title is missing", async () => {
    const response = await request(app)
      .post("/api/v1/tasks")
      .send({ priority: "high" });
    expect(response.status).toBe(422);
  });

  it("returns 422 for an invalid priority", async () => {
    const response = await request(app)
      .post("/api/v1/tasks")
      .send({ title: "Task", priority: "urgent" });
    expect(response.status).toBe(422);
  });
});

describe("GET /api/v1/tasks/:taskId", () => {
  it("returns 200 for an existing task", async () => {
    const sample = await createSampleTask();
    const response = await request(app).get(`/api/v1/tasks/${sample.id}`);
    expect(response.status).toBe(200);
    expect(response.body.id).toBe(sample.id);
  });

  it("returns 404 for a non-existent task", async () => {
    const response = await request(app).get(
      "/api/v1/tasks/00000000-0000-0000-0000-000000000000"
    );
    expect(response.status).toBe(404);
    expect(response.body.detail.error).toBe("not_found");
  });
});

describe("GET /api/v1/tasks", () => {
  it("returns 200 with an empty list", async () => {
    const response = await request(app).get("/api/v1/tasks");
    expect(response.status).toBe(200);
    expect(response.body).toEqual([]);
  });

  it("returns created tasks", async () => {
    const sample = await createSampleTask();
    const response = await request(app).get("/api/v1/tasks");
    expect(response.status).toBe(200);
    expect(response.body).toHaveLength(1);
    expect(response.body[0].id).toBe(sample.id);
  });

  it("filters by status via query parameter", async () => {
    await request(app)
      .post("/api/v1/tasks")
      .send({ title: "Task 1", priority: "low" });
    const task2 = await request(app)
      .post("/api/v1/tasks")
      .send({ title: "Task 2", priority: "high" });

    await request(app)
      .patch(`/api/v1/tasks/${task2.body.id}`)
      .send({ status: "in_progress" });

    const response = await request(app).get("/api/v1/tasks?status=pending");
    expect(response.status).toBe(200);
    expect(response.body).toHaveLength(1);
    expect(response.body[0].title).toBe("Task 1");
  });

  it("filters by priority via query parameter", async () => {
    await request(app)
      .post("/api/v1/tasks")
      .send({ title: "Low", priority: "low" });
    await request(app)
      .post("/api/v1/tasks")
      .send({ title: "Critical", priority: "critical" });

    const response = await request(app).get("/api/v1/tasks?priority=critical");
    expect(response.status).toBe(200);
    expect(response.body).toHaveLength(1);
    expect(response.body[0].title).toBe("Critical");
  });

  it("returns an empty list when no tasks match filters", async () => {
    await createSampleTask();
    const response = await request(app).get("/api/v1/tasks?status=completed");
    expect(response.status).toBe(200);
    expect(response.body).toEqual([]);
  });
});

describe("PATCH /api/v1/tasks/:taskId", () => {
  it("returns 200 with updated data", async () => {
    const sample = await createSampleTask();
    const response = await request(app)
      .patch(`/api/v1/tasks/${sample.id}`)
      .send({ title: "Updated Title" });
    expect(response.status).toBe(200);
    expect(response.body.title).toBe("Updated Title");
  });

  it("returns 404 for a non-existent task", async () => {
    const response = await request(app)
      .patch("/api/v1/tasks/00000000-0000-0000-0000-000000000000")
      .send({ title: "Nothing" });
    expect(response.status).toBe(404);
  });

  it("returns 400 for an invalid status transition", async () => {
    const sample = await createSampleTask();
    const response = await request(app)
      .patch(`/api/v1/tasks/${sample.id}`)
      .send({ status: "completed" }); // pending -> completed is invalid
    expect(response.status).toBe(400);
    expect(response.body.detail.error).toBe("invalid_status_transition");
  });

  it("succeeds for a valid status transition", async () => {
    const sample = await createSampleTask();
    const response = await request(app)
      .patch(`/api/v1/tasks/${sample.id}`)
      .send({ status: "in_progress" });
    expect(response.status).toBe(200);
    expect(response.body.status).toBe("in_progress");
  });
});

describe("DELETE /api/v1/tasks/:taskId", () => {
  it("returns 204 on success and removes the task", async () => {
    const sample = await createSampleTask();
    const response = await request(app).delete(`/api/v1/tasks/${sample.id}`);
    expect(response.status).toBe(204);

    const getResponse = await request(app).get(`/api/v1/tasks/${sample.id}`);
    expect(getResponse.status).toBe(404);
  });

  it("returns 404 for a non-existent task", async () => {
    const response = await request(app).delete(
      "/api/v1/tasks/00000000-0000-0000-0000-000000000000"
    );
    expect(response.status).toBe(404);
  });
});

describe("GET /health", () => {
  it("returns healthy status", async () => {
    const response = await request(app).get("/health");
    expect(response.status).toBe(200);
    expect(response.body).toEqual({ status: "healthy" });
  });
});
