# Project Rules & Context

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

## Code changes and proposals
- Always write unit tests for new features and ensure they pass before merging.
- Always write typed code and ensure type checks pass before merging.

## File paths and structure
- view (outer layer, API endpoints) - `./views/`
- domain (business logic) - `./domain/`
- helpers (utility functions) - `./helpers/`
- tests (unit tests) - `./tests/`
- schemas (data validation and serialization) - `./schemas.py`