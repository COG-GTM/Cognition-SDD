# Task Tracker API — Express/TypeScript port

An Express + TypeScript port of the FastAPI reference Task Tracker API located
in [`../windsurf`](../windsurf). It is a self-contained CRUD API backed by an
in-memory repository (no external database), preserving the original endpoint
paths, status codes, response shapes, status-transition rules, and filtering
behavior.

This port lives **alongside** the Python implementation; the Python app under
`../windsurf` is unchanged.

## Stack mapping

| FastAPI (Python)        | Express (TypeScript)                  |
| ----------------------- | ------------------------------------- |
| `fastapi` / `uvicorn`   | `express`                             |
| `pydantic` models       | `zod` schemas + inferred types        |
| `uuid.uuid4`            | `uuid` (`v4`)                         |
| `pytest` + `TestClient` | `jest` + `supertest`                  |

## Layout

```
express-ts/
├── src/
│   ├── models/task.ts            # Zod schemas + TS types + enums
│   ├── repositories/taskRepository.ts  # In-memory store (CRUD)
│   ├── services/taskService.ts   # Business logic + status transitions
│   ├── api/tasks.ts              # Express router for /api/v1/tasks
│   ├── app.ts                    # App factory (mounts router + /health)
│   └── index.ts                  # Server entry point
└── tests/
    ├── unit/                     # models, repository, service
    └── integration/              # api (supertest)
```

## API

Base path: `/api/v1/tasks`

| Method | Path         | Success | Notes                                            |
| ------ | ------------ | ------- | ------------------------------------------------ |
| POST   | `/`          | 201     | Create; status defaults to `pending`             |
| GET    | `/`          | 200     | List; optional `?status=` and `?priority=`       |
| GET    | `/:taskId`   | 200     | Get by id; 404 if missing                        |
| PATCH  | `/:taskId`   | 200     | Partial update; 404 missing, 400 bad transition  |
| DELETE | `/:taskId`   | 204     | Delete; 404 if missing                           |

Validation failures return `422`. Error bodies mirror FastAPI's
`{ "detail": ... }` envelope.

### Status transitions

```
pending      -> in_progress, cancelled
in_progress  -> completed, cancelled
completed    -> (none)
cancelled    -> (none)
```

Same-status updates are a no-op and allowed.

## Scripts

```bash
npm install
npm run build   # tsc -> dist/
npm run lint    # eslint
npm test        # jest (unit + integration)
npm run dev     # ts-node src/index.ts (defaults to PORT 8000)
npm start       # node dist/index.js (after build)
```

## Notes on parity

- Response keys are snake_case (`created_at`, `updated_at`) to match the
  Pydantic/FastAPI JSON output.
- Timestamps are ISO 8601 UTC strings.
- Partial updates skip `null`/omitted fields, matching Pydantic's
  `model_dump(exclude_none=True)`.
