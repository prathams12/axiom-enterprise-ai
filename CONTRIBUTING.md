# Contributing to AXIOM

Thank you for your interest in contributing to AXIOM.

## Development Workflow

1. Create or identify a GitHub issue.
2. Create a dedicated development branch.
3. Implement the required changes.
4. Add or update relevant tests.
5. Update documentation.
6. Review the proposed changes.
7. Submit a pull request.
8. Address review feedback.
9. Merge after validation.

## Branch Naming Convention

Use the following format:

    type/issue-number-short-description

Examples:

- feat/12-document-ingestion
- fix/18-retrieval-filter
- docs/23-system-architecture
- test/27-query-routing
- chore/31-dependency-update

## Commit Message Convention

Follow Conventional Commits.

Examples:

- feat(rag): implement hybrid retrieval
- fix(sql): correct aggregation logic
- docs: update architecture documentation
- test(api): add request validation tests
- ci: configure automated testing

## Engineering Standards

- Write maintainable and readable code.
- Use Python type annotations.
- Handle errors explicitly.
- Use structured logging.
- Maintain appropriate test coverage.
- Document significant design decisions.
- Avoid unnecessary dependencies.

## AI Engineering Standards

- Maintain reproducible evaluation datasets.
- Record model and prompt versions.
- Evaluate retrieval and generation separately.
- Document known model limitations.
- Validate generated queries and tool requests.
- Preserve evidence traceability.

## Data Protection

- Never commit API keys or credentials.
- Use synthetic or approved public datasets.
- Remove sensitive information from logs.
- Keep private configuration outside version control.

## Pull Requests

Pull requests should reference the relevant issue,
describe the implementation and include evidence
of appropriate validation.