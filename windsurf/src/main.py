"""Task Tracker API — Main application entry point.

A reference implementation built with Spec-Driven Development (SDD)
and Test-Driven Development (TDD) using Windsurf.

Run with: uvicorn src.main:app --reload
"""

from fastapi import FastAPI

from src.api.tasks import router as tasks_router

app = FastAPI(
    title="Task Tracker API",
    description=(
        "A RESTful API for tracking tasks, built using Spec-Driven Development "
        "and Test-Driven Development workflows with Windsurf. "
        "See the /specs directory for the full specification that drove "
        "this implementation."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.include_router(tasks_router)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Health check endpoint.

    Returns:
        A simple status message confirming the API is running.
    """
    return {"status": "healthy"}
