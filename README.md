# SkillSwap – Peer-to-Peer Skill Learning & Knowledge Exchange Platform

[![Python](https://img.shields.io/badge/Python-3.11-C84B31.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-2D6A4F.svg)](https://flask.palletsprojects.com)
[![Tests](https://img.shields.io/badge/Tests-57_Passing-2D6A4F.svg)](#running-tests)
[![CI](https://github.com/Radhika-Thiriveedhi/skill-swap-website-2/actions/workflows/ci.yml/badge.svg)](https://github.com/Radhika-Thiriveedhi/skill-swap-website-2/actions/workflows/ci.yml)

A full-stack Flask web application where people exchange knowledge and learn new skills through mutual peer collaboration. No paid courses. No paywalls. Just genuine human skill exchange.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Backend language |
| Flask 3.0 | Web framework |
| SQLite + SQLAlchemy | Database |
| Flask-Login | User authentication |
| Werkzeug | Password hashing |
| Flask-WTF / WTForms | Form handling and validation |
| Bootstrap 5 | Responsive UI components |
| Plus Jakarta Sans | Warm, humanized typography |
| Pytest | Automated test suite |

## Setup & Installation

```bash
# 1. Navigate into the project
cd SkillSwap

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Seed the database with realistic sample data
python seed.py

# 5. Run the development server
python run.py
```

Open **http://127.0.0.1:5000** in your browser.

## Demo Credentials

| Role | Email | Password |
|---|---|---|
| Admin | `admin@skillswap.com` | `admin123` |
| Designer | `sarah@skillswap.com` | `password123` |
| Developer | `marcus@skillswap.com` | `password123` |
| Language Coach | `elena@skillswap.com` | `password123` |
| Photographer | `david@skillswap.com` | `password123` |
| Musician | `liam@skillswap.com` | `password123` |
| Marketer | `maya@skillswap.com` | `password123` |

## Running Tests

```bash
cd SkillSwap
python -m pytest tests/ -v
python scripts/verify_platform.py
```

## Project Structure

```
SkillSwap/
├── app.py                  # App entry point (with shell context)
├── run.py                  # Development server launcher
├── config.py               # Dev / Testing / Production configs
├── extensions.py           # Flask extensions (db, login_manager)
├── seed.py                 # Database seeder with realistic profiles
├── requirements.txt
│
├── app/
│   ├── __init__.py         # Application factory
│   ├── models/             # SQLAlchemy ORM models
│   │   ├── user.py
│   │   ├── skill.py        # UserSkill + WantedSkill
│   │   ├── skill_request.py
│   │   ├── session.py
│   │   ├── review.py
│   │   └── notification.py # Notification + Report
│   │
│   ├── routes/             # Blueprint route handlers
│   │   ├── auth_routes.py
│   │   ├── dashboard_routes.py
│   │   ├── profile_routes.py
│   │   ├── skill_routes.py
│   │   ├── request_routes.py
│   │   ├── session_routes.py
│   │   ├── review_routes.py
│   │   ├── notification_routes.py
│   │   ├── admin_routes.py
│   │   └── main_routes.py
│   │
│   ├── services/           # Business logic layer
│   │   ├── matching_service.py      # Smart skill-match algorithm
│   │   ├── notification_service.py  # In-app notifications
│   │   └── scheduling_service.py    # Session scheduling logic
│   │
│   ├── forms/              # WTForms form classes
│   │   ├── auth_forms.py
│   │   ├── profile_forms.py
│   │   └── skill_forms.py
│   │
│   ├── templates/          # Jinja2 HTML templates
│   └── static/             # CSS, JS, and images
│
├── tests/                  # Pytest suite
└── uploads/profile_photos/ # User avatar storage
```

## Smart Matching Algorithm

The matching engine (`app/services/matching_service.py`) scores potential learning partners without any external AI or paid APIs:

1. **Mutual Skill Swap (80–99%)** – You teach what they want, they teach what you want
2. **Mentor Match (60–80%)** – A peer offers exactly what you want to learn
3. **Learner Match (50–70%)** – A peer wants to learn what you can teach
4. **Category Affinity (35–50%)** – Shared discipline interests (e.g. both in Design)

Reputation bonuses (+3 to +5 pts) are added for highly-rated members.

## Design Philosophy

The UI intentionally avoids cold corporate blues in favor of a **warm Terracotta & Clay** palette — earthy, inviting, and human. The color system uses CSS custom properties making theming trivial.

```css
--primary: #C84B31;      /* Terracotta Red */
--secondary: #D97706;    /* Amber Honey */
--sage: #2D6A4F;         /* Sage Green */
--bg-page: #FAF7F2;      /* Warm Off-White */
```


---

## 🔌 JSON API Endpoints
- `GET /health` — Service health status
- `GET /api/stats` — Live community member, skill, and completed session counts
- `GET /skills/api/list` & `GET /skills/api/categories` — Active community skills and categories
- `GET /dashboard/api/summary` — Authenticated user dashboard summary
- `GET /notifications/api/unread-count` — Authenticated user unread alert count
- `GET /requests/api/summary` — Authenticated request status counts
- `GET /sessions/api/summary` — Authenticated learning session status counts
- `GET /reviews/api/summary` — Aggregate peer review count and average rating
- `GET /admin/api/summary` — Admin platform KPI metrics summary

## 👥 Contributors
See [CONTRIBUTORS.md](CONTRIBUTORS.md).

See [CHANGELOG.md](CHANGELOG.md) for release notes.

### Documentation & Governance
- [System Architecture](docs/ARCHITECTURE.md) • [JSON API Reference](docs/API_REFERENCE.md) • [Developer Operating Guide](docs/DEVELOPER_GUIDE.md)
- [Contributing Guidelines](CONTRIBUTING.md) • [Code of Conduct](CODE_OF_CONDUCT.md) • [Security Policy](SECURITY.md)
