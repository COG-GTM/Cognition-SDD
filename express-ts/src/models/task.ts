/**
 * Task data models.
 *
 * Defines the core data structures for the Task Tracker API including
 * enums for status and priority, and Zod schemas for validation.
 *
 * Ported from windsurf/src/models/task.py (Pydantic -> Zod).
 * Spec Reference: windsurf/specs/example-task-tracker-api/design.md - Data Models section
 */

import { z } from "zod";

/**
 * Valid task statuses.
 * Spec Reference: REQ-006 - Status Transition Rules
 */
export const TaskStatus = {
  PENDING: "pending",
  IN_PROGRESS: "in_progress",
  COMPLETED: "completed",
  CANCELLED: "cancelled",
} as const;

export type TaskStatus = (typeof TaskStatus)[keyof typeof TaskStatus];

export const taskStatusSchema = z.enum([
  TaskStatus.PENDING,
  TaskStatus.IN_PROGRESS,
  TaskStatus.COMPLETED,
  TaskStatus.CANCELLED,
]);

/**
 * Valid task priority levels.
 * Spec Reference: REQ-001 - Task priority must be one of these values
 */
export const TaskPriority = {
  LOW: "low",
  MEDIUM: "medium",
  HIGH: "high",
  CRITICAL: "critical",
} as const;

export type TaskPriority = (typeof TaskPriority)[keyof typeof TaskPriority];

export const taskPrioritySchema = z.enum([
  TaskPriority.LOW,
  TaskPriority.MEDIUM,
  TaskPriority.HIGH,
  TaskPriority.CRITICAL,
]);

/**
 * Title field shared by create/update. Length is validated against the raw
 * string (1-200), then trimmed, then rejected if blank — mirroring the
 * Pydantic Field(min_length, max_length) + field_validator behavior.
 */
const titleSchema = z
  .string()
  .min(1, { message: "Title must be at least 1 character" })
  .max(200, { message: "Title must be at most 200 characters" })
  .transform((v) => v.trim())
  .refine((v) => v.length > 0, { message: "Title must not be blank" });

const descriptionSchema = z
  .string()
  .max(2000, { message: "Description must be at most 2000 characters" });

/**
 * Schema for creating a new task.
 * Spec Reference: REQ-001, REQ-NF-001
 */
export const taskCreateSchema = z.object({
  title: titleSchema,
  description: descriptionSchema.nullish(),
  priority: taskPrioritySchema,
});

export type TaskCreate = z.infer<typeof taskCreateSchema>;

/**
 * Schema for updating an existing task. All fields are optional to support
 * partial updates.
 * Spec Reference: REQ-004
 */
export const taskUpdateSchema = z.object({
  title: titleSchema.optional(),
  description: descriptionSchema.nullish(),
  status: taskStatusSchema.optional(),
  priority: taskPrioritySchema.optional(),
});

export type TaskUpdate = z.infer<typeof taskUpdateSchema>;

/**
 * Complete task representation. This is the response shape returned by the
 * API; keys are snake_case to match the FastAPI/Pydantic output exactly.
 * Spec Reference: REQ-NF-002 - API Response Format
 */
export interface Task {
  id: string;
  title: string;
  description: string | null;
  status: TaskStatus;
  priority: TaskPriority;
  created_at: string;
  updated_at: string;
}

/**
 * Optional filters accepted by the list endpoint.
 */
export const taskListQuerySchema = z
  .object({
    status: taskStatusSchema.optional(),
    priority: taskPrioritySchema.optional(),
  })
  .strip();

export type TaskListQuery = z.infer<typeof taskListQuerySchema>;
