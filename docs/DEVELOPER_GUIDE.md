# SkillSwap Developer Operating Guide

## 1. Environment Setup

```bash
python -m venv venv
venv\Scripts\activate      # Windows PowerShell
pip install -r requirements.txt
```

## 2. Database Seeding & Development Server

```bash
python seed.py
python run.py
```

Visit `http://127.0.0.1:5000` in your browser.

## 3. Running Automated Tests & Platform Verification

```bash
python -m pytest tests/ -v
python scripts/verify_platform.py
```

All tests execute against isolated in-memory SQLite (`TestingConfig`) so local `instance/skillswap.db` remains untouched.

## 4. Environment Configuration Keys

- `SECRET_KEY`: Session signing key in production deployments.
- `DATABASE_URL`: Optional SQLAlchemy database URI.
- `FLASK_CONFIG`: Configuration selector (`development`, `testing`, `production`).
