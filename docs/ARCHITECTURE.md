# SkillSwap System Architecture

SkillSwap uses a layered Flask Application Factory structure (`app/__init__.py`) separating HTTP blueprints, business services, WTForms validators, and SQLAlchemy ORM persistence:

- **Application Factory (`app/__init__.py`)**: Initializes `SQLAlchemy` and `LoginManager`, registers 10 modular blueprints (`main`, `auth`, `dashboard`, `profile`, `skills`, `requests`, `sessions`, `reviews`, `notifications`, `admin`), handles `403`/`404`/`500` responses, and attaches default HTTP security headers.
- **Service Layer (`app/services/`)**:
  - `MatchingService`: Deterministic scoring engine matching mutual swaps (80–99%), mentor matches, learner matches, category affinity, and review reputation bonuses.
  - `SchedulingService`: Enforces future session validation, state transitions (`scheduled` -> `completed` | `cancelled`), and participant notifications.
  - `NotificationService`: Creates and formats reactive in-app notifications.
- **Relational Models (`app/models/`)**: `User`, `UserSkill`, `WantedSkill`, `SkillRequest`, `Session`, `Review`, `Notification`, and `Report`.
