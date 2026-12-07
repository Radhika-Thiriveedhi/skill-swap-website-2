# Changelog

## [1.0.0] - 2026-12-02

### Added
- User authentication with Werkzeug password hashing and Flask-Login sessions.
- User profiles with avatar upload, bio, location, and weekly availability.
- Offered teaching skills & learning wishlist CRUD with category/level filtering.
- Deterministic `MatchingService` calculating mutual swap, mentor, and category scores.
- Skill exchange request lifecycle (send, accept, decline, cancel) with duplicate guard.
- Peer learning session scheduler with completion and cancellation notifications.
- 1–5 star review and feedback system updating average peer ratings.
- Admin dashboard for user moderation, report resolution, and skill oversight.
- Warm Terracotta & Clay UI theme built with Bootstrap 5.
- Automated Pytest suite covering auth, profiles, skills, matching, requests, sessions, reviews, notifications, admin, and errors.

## [1.1.0] - 2026-12-07

### Added
- JSON summary endpoints: `GET /requests/api/summary`, `GET /sessions/api/summary`, `GET /reviews/api/summary`, and `GET /admin/api/summary`.
- Optional `?category=` filtering support on `GET /skills/api/list`.
- `@media (prefers-reduced-motion: reduce)` and `@media print` CSS accessibility polish.
- Expanded session cancellation, request rejection, isolation, and API test suites.

## [1.2.0] - 2026-12-07

### Added
- GitHub Actions CI pipeline (`.github/workflows/ci.yml`), `pytest.ini`, and expanded `.gitignore`.
- Community & security documentation (`CODE_OF_CONDUCT.md`, `SECURITY.md`, updated `CONTRIBUTING.md`) and manuals (`docs/ARCHITECTURE.md`, `docs/API_REFERENCE.md`, `docs/DEVELOPER_GUIDE.md`).
- HTTP security response headers (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`) and session cookie hardening (`HttpOnly`, `SameSite=Lax`).
- Automated platform diagnostic probe (`scripts/verify_platform.py`) and E2E exchange lifecycle integration suite (`tests/test_integration.py`).

### Changed
- Migrated remaining primary-key route lookups to SQLAlchemy 2.0 `db.get_or_404`.
