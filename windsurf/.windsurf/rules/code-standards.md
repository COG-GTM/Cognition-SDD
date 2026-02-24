# Code Standards

## General Principles

- Write clean, readable, self-documenting code
- Follow the Single Responsibility Principle — each function/class does one thing well
- Prefer composition over inheritance
- Keep functions short (< 30 lines) and focused
- Use meaningful, descriptive names for variables, functions, and classes
- Avoid magic numbers — use named constants
- Handle errors explicitly — never silently swallow exceptions

## Naming Conventions

- **Files**: Use `kebab-case` for file names (e.g., `task-service.ts`, `user-model.py`)
- **Classes**: Use `PascalCase` (e.g., `TaskService`, `UserRepository`)
- **Functions/Methods**: Use `camelCase` (TypeScript/JS) or `snake_case` (Python)
- **Constants**: Use `UPPER_SNAKE_CASE` (e.g., `MAX_RETRY_COUNT`)
- **Interfaces/Types**: Use `PascalCase` prefixed with `I` for interfaces if ambiguous (e.g., `ITaskRepository`)

## Code Organization

- Group imports: standard library first, then third-party, then local modules
- Separate imports with blank lines between groups
- Place constants at the top of the file, after imports
- Export public API explicitly — avoid wildcard exports
- One class per file for primary domain objects

## Documentation

- Every public function must have a docstring/JSDoc describing:
  - What it does (brief description)
  - Parameters and their types
  - Return value and type
  - Exceptions/errors it may throw
- Use inline comments sparingly — only when the "why" is not obvious from the code
- Keep comments up to date — stale comments are worse than no comments

## Type Safety

- Use strict typing everywhere — avoid `any`, `unknown`, or untyped patterns
- Define interfaces/types for all data structures
- Use enums for fixed sets of values
- Validate external input at system boundaries (API endpoints, file reads, etc.)

## Dependency Management

- Pin dependency versions in lock files
- Review new dependencies before adding — prefer well-maintained, minimal packages
- Never import from internal/private paths of external packages
- Keep dependency count minimal — fewer dependencies means smaller attack surface

## Version Control

- Write clear, descriptive commit messages following conventional commits format
- Each commit should represent a single logical change
- Never commit secrets, credentials, or environment-specific configuration
- Use `.gitignore` to exclude build artifacts, IDE files, and local configuration
