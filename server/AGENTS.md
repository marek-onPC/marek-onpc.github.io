# Project Rules & Context

## Priciples
- Follow the DRY priciple (Don't Repeat Yourself) to avoid code duplication and improve maintainability.
- Follow the KISS principle (Keep It Simple, Stupid) to keep the codebase
- Working code only, verify before committing. Avoid committing broken code or code that doesn't work as intended.
- If interpretation is needed, ask for clarification before proceeding. Avoid making assumptions that may lead to incorrect implementations.
- Touch only what task/prompt requires. Avoid making unrelated changes to the codebase to maintain focus and minimize potential issues.
- Keep communication direct and concise. Avoid unnecessary verbosity or ambiguity in messages to ensure clear understanding.
- Do not use emojis in code comments, commit messages, or documentation. Avoid using emojis to maintain a professional and clear communication style.

## Code changes and proposals
- When proposing code changes that touches multiple files, walk though those changes file by file, ask for acceptance for each file before proceeding to the next one. Avoid making large, sweeping changes without review to maintain code quality and minimize potential issues.
- Focus on the task at hand, avoid introducing unrelated changes or features. This helps maintain clarity and ensures that the codebase remains organized and manageable.

## Workflow & Documentation
- Before starting a new feature, read `ROADMAP.md` for current phase priorities.
- Check `SPEC.md` for exact API contracts and acceptance criteria before writing code.
- Never commit secrets or modify `.env` files.
- Always write unit tests for new features and ensure they pass before merging.

## Tech Stack & Commands
- Runtime: Python 3.11
- Python version manager: pyenv (3.11)
- Package Manager: Poetry 1.8.3
- Framework: fastAPI 0.111.0
- Database: MongoDB, pymongo 4.7.3
- Linting: black 24.10.0, flake8 7.1.1, mypy 1.14.1
- Testing framework: pytest 8.2.2
- Test: APP_TYPE=fastapi poetry run python -m pytest . -vv
- Format: black . && flake8 . && mypy .

## Python Environment
- Always run Python and pip commands using `pyenv exec python`.
- Do not use the global `/usr/bin/python` or `python3` binaries.
- Before installing packages, ensure Poetry uses the pyenv Python binary: `poetry env use $(pyenv which python)`
- Install dependencies using `poetry install`.

## Code changes and proposals
- Always write unit tests for new features and ensure they pass before merging.
- Always write typed code and ensure type checks pass before merging.

## File paths and structure
- view (outer layer, API endpoints) - `./views/`
- domain (business logic) - `./domain/`
- helpers (utility functions) - `./helpers/`
- tests (unit tests) - `./tests/`
- schemas (data validation and serialization) - `./schemas.py`

## Commands
- init pyenv shell: `pyenv shell 3.11`
- tests: `APP_TYPE=fastapi poetry run python -m pytest . -vv`
