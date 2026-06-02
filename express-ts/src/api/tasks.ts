/**
 * Task API router.
 *
 * Defines HTTP endpoints for task CRUD operations. Maps HTTP concerns
 * (status codes, error responses) to service layer operations.
 *
 * Ported from windsurf/src/api/tasks.py.
 * Spec Reference: windsurf/specs/example-task-tracker-api/design.md - API Contracts
 */

import { Request, Response, Router } from "express";
import { ZodError } from "zod";

import {
  taskCreateSchema,
  taskListQuerySchema,
  taskUpdateSchema,
} from "../models/task";
import { TaskRepository } from "../repositories/taskRepository";
import {
  InvalidStatusTransitionError,
  TaskNotFoundError,
  TaskService,
} from "../services/taskService";

// Initialize repository and service.
// In a production application, these would be injected via dependency injection.
let repository = new TaskRepository();
let service = new TaskService(repository);

/** Get the task service instance. */
export function getService(): TaskService {
  return service;
}

/**
 * Reset the service with a fresh repository. Used for testing to ensure
 * clean state between tests.
 */
export function resetService(): TaskService {
  repository = new TaskRepository();
  service = new TaskService(repository);
  return service;
}

/**
 * Convert a ZodError into a FastAPI-style 422 validation payload:
 * `{ "detail": [ { loc, msg, type }, ... ] }`.
 */
function validationErrorBody(error: ZodError): { detail: unknown[] } {
  return {
    detail: error.issues.map((issue) => ({
      loc: ["body", ...issue.path],
      msg: issue.message,
      type: issue.code,
    })),
  };
}

const router = Router();

/**
 * POST /api/v1/tasks - Create a new task. Status defaults to 'pending'.
 * Spec Reference: REQ-001
 */
router.post("/", (req: Request, res: Response) => {
  const parsed = taskCreateSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(422).json(validationErrorBody(parsed.error));
    return;
  }
  const task = service.createTask(parsed.data);
  res.status(201).json(task);
});

/**
 * GET /api/v1/tasks - List tasks, optionally filtered by status/priority.
 * Spec Reference: REQ-003
 */
router.get("/", (req: Request, res: Response) => {
  const parsed = taskListQuerySchema.safeParse(req.query);
  if (!parsed.success) {
    res.status(422).json(validationErrorBody(parsed.error));
    return;
  }
  const tasks = service.listTasks({
    status: parsed.data.status,
    priority: parsed.data.priority,
  });
  res.status(200).json(tasks);
});

/**
 * GET /api/v1/tasks/:taskId - Retrieve a single task by ID.
 * Spec Reference: REQ-002
 */
router.get("/:taskId", (req: Request, res: Response) => {
  try {
    const task = service.getTask(req.params.taskId);
    res.status(200).json(task);
  } catch (err) {
    if (err instanceof TaskNotFoundError) {
      res.status(404).json({
        detail: { error: "not_found", message: err.message },
      });
      return;
    }
    throw err;
  }
});

/**
 * PATCH /api/v1/tasks/:taskId - Partially update a task. Only provided
 * fields are changed. Status transitions are validated.
 * Spec Reference: REQ-004, REQ-006
 */
router.patch("/:taskId", (req: Request, res: Response) => {
  const parsed = taskUpdateSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(422).json(validationErrorBody(parsed.error));
    return;
  }
  try {
    const task = service.updateTask(req.params.taskId, parsed.data);
    res.status(200).json(task);
  } catch (err) {
    if (err instanceof TaskNotFoundError) {
      res.status(404).json({
        detail: { error: "not_found", message: err.message },
      });
      return;
    }
    if (err instanceof InvalidStatusTransitionError) {
      res.status(400).json({
        detail: {
          error: "invalid_status_transition",
          message: err.message,
          fields: {
            status: {
              current: err.currentStatus,
              requested: err.requestedStatus,
              allowed: err.allowedTransitions,
            },
          },
        },
      });
      return;
    }
    throw err;
  }
});

/**
 * DELETE /api/v1/tasks/:taskId - Permanently remove a task by its ID.
 * Spec Reference: REQ-005
 */
router.delete("/:taskId", (req: Request, res: Response) => {
  try {
    service.deleteTask(req.params.taskId);
    res.status(204).send();
  } catch (err) {
    if (err instanceof TaskNotFoundError) {
      res.status(404).json({
        detail: { error: "not_found", message: err.message },
      });
      return;
    }
    throw err;
  }
});

export { router };
