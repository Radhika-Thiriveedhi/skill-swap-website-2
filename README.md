# SkillSwap – Peer-to-Peer Skill Learning & Knowledge Exchange Platform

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
