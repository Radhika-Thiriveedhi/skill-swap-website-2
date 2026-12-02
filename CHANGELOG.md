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
