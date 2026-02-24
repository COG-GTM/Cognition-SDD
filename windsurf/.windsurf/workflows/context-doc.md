# Context Document Generation Workflow

This workflow guides Cascade through generating comprehensive context documents for existing codebases. Context documents capture the architecture, patterns, and tribal knowledge that exist in code but aren't documented anywhere.

## Trigger

Invoke this workflow to document an existing codebase. Usage: `/context-doc [path or description of codebase]`

## Steps

### Step 1: Codebase Survey

Perform a high-level scan of the project:

- Identify the language(s), frameworks, and build tools
- Map the directory structure and module organization
- Count files, lines of code, and test coverage
- Identify configuration files and their purpose
- List all external dependencies and their versions

Output a **Project Overview** section.

### Step 2: Architecture Extraction

Analyze the code structure to identify:

- **Entry points**: Where does execution start? (main files, API routers, event handlers)
- **Layers**: How is the code organized? (controllers, services, repositories, models)
- **Data flow**: How does data move through the system? (request → service → database → response)
- **Integration points**: What external systems does this connect to? (databases, APIs, queues, file systems)
- **Configuration**: How is the system configured? (env vars, config files, feature flags)

Output an **Architecture** section with component descriptions and relationships.

### Step 3: Data Model Documentation

Document all data structures:

- Database schemas (tables, columns, types, constraints, relationships)
- API request/response shapes
- Internal data transfer objects
- Enums and constants

Output a **Data Models** section.

### Step 4: API and Interface Inventory

Catalog all external interfaces:

- REST/GraphQL endpoints with methods, paths, parameters, and response shapes
- Message queue topics and message formats
- File system inputs/outputs
- CLI commands and arguments

Output an **API Reference** section.

### Step 5: Business Logic Map

Identify and document core business logic:

- Validation rules
- Calculation logic
- State machines and workflow transitions
- Access control rules
- Scheduled jobs and background processes

Output a **Business Logic** section.

### Step 6: Pattern Recognition

Document recurring patterns in the codebase:

- Error handling patterns
- Authentication/authorization patterns
- Logging conventions
- Testing patterns
- Code organization conventions

Output a **Patterns and Conventions** section.

### Step 7: Compile Context Document

Assemble all sections into a single context document:

```markdown
# Context Document: [Project Name]

Generated: [date]
Source: [repository/path]

## Project Overview
[from Step 1]

## Architecture
[from Step 2]

## Data Models
[from Step 3]

## API Reference
[from Step 4]

## Business Logic
[from Step 5]

## Patterns and Conventions
[from Step 6]

## Known Issues and Technical Debt
[any issues discovered during analysis]

## Recommendations
[suggested improvements based on analysis]
```

## Usage

This context document serves multiple purposes:

- **Onboarding**: New team members can understand the system quickly
- **Modernization**: Provides the "legacy context" needed for the Legacy Modernization workflow
- **AI Context**: Gives Cascade comprehensive understanding of the codebase for future tasks
- **Audit**: Documents the current state for compliance and review purposes
