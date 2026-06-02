/**
 * Task Tracker API - Express application factory.
 *
 * Express/TypeScript port of the FastAPI reference implementation in
 * ../windsurf. Builds the Express app, mounts the tasks router, and exposes
 * a health check endpoint.
 */

import express, { Express, Request, Response } from "express";

import { router as tasksRouter } from "./api/tasks";

export function createApp(): Express {
  const app = express();
  app.use(express.json());

  app.use("/api/v1/tasks", tasksRouter);

  app.get("/health", (_req: Request, res: Response) => {
    res.status(200).json({ status: "healthy" });
  });

  return app;
}
