# Security Standards

## Classification and Handling

- Never store classified or sensitive data in source code repositories
- All code in this repository is UNCLASSIFIED
- Follow the principle of least privilege in all access control decisions
- Assume all external input is untrusted

## Authentication and Authorization

- Use token-based authentication (JWT or equivalent) for API endpoints
- Implement role-based access control (RBAC) for authorization
- Never store passwords in plaintext — use bcrypt, scrypt, or Argon2
- Enforce minimum password complexity requirements
- Implement account lockout after repeated failed attempts
- Use secure session management with appropriate timeouts

## Secrets Management

- Never commit secrets, API keys, tokens, or credentials to version control
- Use environment variables or a secrets management service for all sensitive configuration
- Rotate secrets on a regular schedule
- Use `.env.example` files to document required environment variables (with placeholder values only)
- Add `.env` to `.gitignore` — always

## Input Validation

- Validate all input at the system boundary (API controllers, form handlers)
- Use allowlists over denylists for input validation
- Sanitize data before rendering in HTML to prevent XSS
- Use parameterized queries to prevent SQL injection — never concatenate user input into queries
- Validate file uploads: check type, size, and content
- Implement rate limiting on all public-facing endpoints

## Data Protection

- Encrypt data in transit using TLS 1.2+
- Encrypt sensitive data at rest
- Minimize data collection — only collect what is necessary
- Implement proper data retention and deletion policies
- Log access to sensitive data for audit purposes
- Never log sensitive data (passwords, tokens, PII)

## Dependency Security

- Scan dependencies for known vulnerabilities on every build
- Keep dependencies updated — address critical CVEs within 48 hours
- Use lockfiles to ensure reproducible builds
- Prefer packages with active maintenance and security track records
- Review transitive dependencies periodically

## Logging and Monitoring

- Log security-relevant events: authentication attempts, authorization failures, input validation failures
- Use structured logging (JSON format) for machine-parseable audit trails
- Include correlation IDs for request tracing across services
- Never log sensitive data: passwords, tokens, credit card numbers, PII
- Set appropriate log levels: ERROR for security failures, WARN for suspicious activity, INFO for audit events
- Retain logs according to organizational policy (minimum 90 days)

## API Security

- Use HTTPS for all API endpoints — no exceptions
- Implement proper CORS configuration — never use wildcard origins in production
- Set appropriate security headers:
  - `Content-Security-Policy`
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: DENY`
  - `Strict-Transport-Security`
- Version all APIs to support graceful deprecation
- Return appropriate HTTP status codes — never expose stack traces in production responses

## Container and Deployment Security

- Use minimal base images (Alpine, distroless)
- Run containers as non-root users
- Scan container images for vulnerabilities before deployment
- Use read-only file systems where possible
- Limit container resource usage (CPU, memory)
- Never run with `--privileged` flag

## Code Review Security Checklist

Before approving any PR, verify:
- [ ] No secrets or credentials in the code
- [ ] Input validation on all external boundaries
- [ ] Parameterized queries for database operations
- [ ] Proper error handling (no sensitive info in error messages)
- [ ] Authentication/authorization checks on protected endpoints
- [ ] Logging of security-relevant events
- [ ] Dependencies scanned for vulnerabilities
