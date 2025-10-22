# Agent Instructions for `ora-mig-to-sqlserver`

## Scope
These instructions apply to the entire repository unless a nested `AGENTS.md` overrides them.

## Development Workflow
1. Review the specification (`OracleToSqlServerConversionSpec.md`) and task list (`TASKS.md`) before making changes to ensure alignment with the documented plan.
2. Keep documentation up to date when functionality or workflows change.
3. When modifying Python code under `src/` or tests under `tests/`, add or update unit tests as needed.
4. Run `pytest` locally and ensure it passes before submitting changes that affect executable code.

## Style and Quality Expectations
- Follow clear, self-documenting coding practices and include docstrings or inline comments where clarity is needed.
- Prefer small, composable functions and avoid duplicating logic across modules.
- Maintain structured logging patterns defined in `src/ora2mssql/logging.py` when introducing new log statements.
- Surface meaningful error messages by reusing error types from `src/ora2mssql/errors.py` or extending them thoughtfully.

## Pull Request Guidance
- Summarize the scope of changes and associated tests in the PR body.
- Reference related tasks from `TASKS.md` when applicable.
- Ensure the PR description clearly states any new assumptions or limitations introduced.
