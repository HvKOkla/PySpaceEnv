# AGENTS.md

## Project
PySpaceEnv — space environment models for aerospace applications.

## Setup
- Python >= 3.10
- `pip install -r requirements-dev.txt && pip install -e .`

## Commands
- Tests: `pytest -v`
- Lint: `ruff check src tests`
- Format: `ruff format src tests`

## Conventions
- Code and docstrings in English.
- Type hints where reasonable.
- Keep modules small and focused.
- Tests must be analytical where possible.