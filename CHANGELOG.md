# Changelog

## [1.0.0] - 2026-12-02

### Added
- User authentication with Werkzeug password hashing and Flask-Login sessions.
- User profiles with avatar upload, bio, location, and weekly availability.
- Offered teaching skills & learning wishlist CRUD with category/level filtering.
- Deterministic `MatchingService` calculating mutual swap, mentor, and category scores.
- Skill exchange request lifecycle (send, accept, decline, cancel) with duplicate guard.
