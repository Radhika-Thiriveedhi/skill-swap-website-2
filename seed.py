import os
from datetime import datetime, timedelta
from app import create_app
from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.review import Review
from app.models.notification import Notification

app = create_app('development')

def seed_database():
    with app.app_context():
        print("Clearing and creating database tables...")
        db.drop_all()
        db.create_all()

        print("Seeding users...")
        # 1. Admin
        admin = User(
            full_name="Admin Team",
            username="admin",
            email="admin@skillswap.com",
            role="admin",
            location="Global / Remote",
            bio="SkillSwap platform moderation and community support administrator.",
            availability="Full-time"
        )
        admin.set_password("admin123")
        db.session.add(admin)

        # 2. Sarah Chen (UI/UX Designer)
        sarah = User(
            full_name="Sarah Chen",
            username="sarah_ux",
            email="sarah@skillswap.com",
            role="learner",
            location="San Francisco, CA",
            bio="Lead product designer with 6+ years at design studios. Passionate about design systems, auto-layout, and micro-interactions. Looking to automate user research workflows using Python!",
            availability="Weekday Evenings & Saturdays"
        )
        sarah.set_password("password123")
        db.session.add(sarah)

        # 3. Marcus Vance (Python Developer)
        marcus = User(
            full_name="Marcus Vance",
            username="marcus_dev",
            email="marcus@skillswap.com",
            role="learner",
            location="Austin, TX",
            bio="Senior backend engineer specializing in Python, Flask, and distributed systems. I build side products and desperately need clean, human-centered UI/UX design guidance for my indie SaaS.",
            availability="Weekends & Flexible"
        )
        marcus.set_password("password123")
        db.session.add(marcus)

        # 4. Elena Rostova (Polyglot & Language Coach)
        elena = User(
            full_name="Elena Rostova",
            username="elena_polyglot",
            email="elena@skillswap.com",
            role="learner",
            location="Montreal, Canada",
            bio="Language coach and polyglot speaking 4 languages fluently. I love immersive conversational practice. In my free time, I want to learn manual camera controls and Lightroom color grading.",
            availability="Weekday Mornings"
        )
        elena.set_password("password123")
        db.session.add(elena)

        # 5. David Kim (Photographer)
        david = User(
            full_name="David Kim",
            username="david_photo",
            email="david@skillswap.com",
            role="learner",
            location="Seattle, WA",
            bio="Freelance photographer and digital editor for outdoor brands. Traveling to South America next winter and eager to learn conversational Spanish from scratch!",
            availability="Flexible / Weekdays"
        )
        david.set_password("password123")
        db.session.add(david)

        # 6. Liam O'Connor (Guitarist & Songwriter)
        liam = User(
            full_name="Liam O'Connor",
            username="liam_guitar",
            email="liam@skillswap.com",
            role="learner",
            location="Nashville, TN",
            bio="Acoustic and fingerstyle guitar player with 9 years performing and teaching. Ready to teach beginner chords or advanced modal theory in exchange for growth marketing and copywriting.",
            availability="Weekend Afternoons"
        )
        liam.set_password("password123")
        db.session.add(liam)

        # 7. Maya Patel (Growth Marketer)
        maya = User(
            full_name="Maya Patel",
            username="maya_market",
            email="maya@skillswap.com",
            role="learner",
            location="New York, NY",
            bio="Head of marketing at an ed-tech startup. Expert in SEO, storytelling, and copy that converts. Dusting off my acoustic guitar and need patient guidance with chords and rhythm!",
            availability="Weekday Evenings"
        )
        maya.set_password("password123")
        db.session.add(maya)

        db.session.commit()
        print("Users created.")


        db.session.commit()

if __name__ == '__main__':
    seed_database()
