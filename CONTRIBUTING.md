# Contributing to SkillSwap

Thank you for helping improve **SkillSwap**!

## Development Workflow

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   pip install -r requirements.txt
   ```
2. Run the full test suite and platform diagnostic check before opening a pull request:
   ```bash
   python -m pytest tests/ -v
   python scripts/verify_platform.py
   ```

## Branch Naming Convention
- `feat/<topic>` for new features and JSON APIs
- `refactor/<topic>` for clean modularization and ORM modernizations
- `style/<topic>` for warm Terracotta CSS and accessibility updates
- `fix/<topic>` for bug fixes
- `test/<topic>` for unit, integration, and regression tests
- `docs/<topic>` for documentation manuals and developer guides
- `ci/<topic>` for GitHub Actions and test configuration

## Pull Request Checklist
1. Keep routes thin and encapsulate shared domain rules inside `app/services/`.
2. Preserve isolated `create_app('testing')` in-memory execution in all automated tests.
3. Preserve the warm Terracotta & Clay palette across UI changes.
4. See [CONTRIBUTORS.md](CONTRIBUTORS.md) for current project contributors.
