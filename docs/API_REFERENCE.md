# SkillSwap JSON API Reference

| Endpoint | Auth Scope | Description |
| --- | --- | --- |
| `GET /health` | Public | Service health check (`{'status': 'ok', 'service': 'SkillSwap'}`) |
| `GET /api/stats` | Public | Active member count, offered skills count, completed sessions |
| `GET /skills/api/list` | Public | Offered active skills feed (optional `?category=` filter) |
| `GET /skills/api/categories` | Public | Supported skill categories and proficiency levels |
| `GET /reviews/api/summary` | Public | Total published review count and average star rating |
| `GET /dashboard/api/summary` | Login | Authenticated user offered/wanted/completed/unread summary |
| `GET /notifications/api/unread-count` | Login | Unread alert count for current user |
| `GET /requests/api/summary` | Login | Sent, received, pending, and accepted request counts |
| `GET /sessions/api/summary` | Login | Upcoming, completed, and cancelled session counts |
| `GET /admin/api/summary` | Admin | Platform-wide KPI counts and pending moderation reports |
