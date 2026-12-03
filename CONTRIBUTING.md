# Contributing to SkillSwap

Thank you for helping improve SkillSwap!

## Branch Naming Convention
- `feat/<topic>` for new capabilities
- `ui/<topic>` for templates and views
- `style/<topic>` for CSS and static assets
- `fix/<topic>` for bug fixes
- `test/<topic>` for automated tests
- `docs/<topic>` for documentation updates

## Pull Request Checklist
1. Run `python -m pytest tests/ -v` and confirm all tests pass.
2. Keep routes thin and move domain logic into `app/services/`.
3. Preserve the warm Terracotta & Clay palette (avoid cold corporate blues).

4. See [CONTRIBUTORS.md](CONTRIBUTORS.md) for current project maintainers and contributors.
