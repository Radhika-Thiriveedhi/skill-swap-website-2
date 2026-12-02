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

        print("Seeding skills offered...")
        skills_data = [
            # Sarah
            UserSkill(user_id=sarah.id, skill_name="UI/UX Design & Figma", category="Design & Creative", proficiency_level="Expert", years_of_experience=6, description="End-to-end design workflows: wireframing, high-fidelity prototypes, components, tokens, and design handoff."),
            UserSkill(user_id=sarah.id, skill_name="Design Systems Architecture", category="Design & Creative", proficiency_level="Advanced", years_of_experience=4, description="Structuring atomic design systems in Figma with auto-layout v5, variants, and documentation."),
            
            # Marcus
            UserSkill(user_id=marcus.id, skill_name="Python Backend & Flask APIs", category="Programming & Tech", proficiency_level="Expert", years_of_experience=7, description="Clean RESTful API design, database modeling with SQLAlchemy, test-driven development, and deployment."),
            UserSkill(user_id=marcus.id, skill_name="Database Architecture & SQL", category="Programming & Tech", proficiency_level="Advanced", years_of_experience=5, description="Relational schema modeling, index optimization, query tuning, and SQLite/PostgreSQL best practices."),

            # Elena
            UserSkill(user_id=elena.id, skill_name="Conversational Spanish", category="Languages", proficiency_level="Expert", years_of_experience=8, description="Practical conversational fluency, everyday slang, pronunciation correction, and cultural context."),
            UserSkill(user_id=elena.id, skill_name="Russian for Beginners", category="Languages", proficiency_level="Expert", years_of_experience=10, description="Cyrillic alphabet, essential grammar patterns, and real conversational dialogues."),

            # David
            UserSkill(user_id=david.id, skill_name="Digital Photography & Composition", category="Photography & Video", proficiency_level="Expert", years_of_experience=7, description="Mastering camera manual mode (aperture, shutter, ISO), framing, golden hour natural lighting, and storytelling."),
            UserSkill(user_id=david.id, skill_name="Adobe Lightroom Color Grading", category="Photography & Video", proficiency_level="Advanced", years_of_experience=6, description="Tone curve manipulation, color calibration, selective masking, and film simulation presets."),

            # Liam
            UserSkill(user_id=liam.id, skill_name="Acoustic Guitar & Chords", category="Music & Audio", proficiency_level="Expert", years_of_experience=9, description="Fingerpicking techniques, open chords, barre transitions, rhythm strumming, and ear training."),
            UserSkill(user_id=liam.id, skill_name="Music Production in Ableton", category="Music & Audio", proficiency_level="Advanced", years_of_experience=5, description="Beatmaking, MIDI arrangement, basic mixing, EQ, and vocal processing."),

            # Maya
            UserSkill(user_id=maya.id, skill_name="SEO & Content Strategy", category="Business & Marketing", proficiency_level="Expert", years_of_experience=5, description="Keyword research, content clusters, technical SEO audits, and organic traffic growth tactics."),
            UserSkill(user_id=maya.id, skill_name="Persuasive Copywriting", category="Writing & Content", proficiency_level="Advanced", years_of_experience=4, description="Writing landing page copy, email newsletters, and value propositions that connect authentically.")
        ]
        db.session.add_all(skills_data)
        db.session.commit()

        print("Seeding skills wanted (learning wishlist)...")
        wanted_data = [
            WantedSkill(user_id=sarah.id, skill_name="Python Backend & Flask APIs", category="Programming & Tech", target_level="Beginner", notes="Want to build lightweight automated scripts and understand API backends."),
            WantedSkill(user_id=marcus.id, skill_name="UI/UX Design & Figma", category="Design & Creative", target_level="Intermediate", notes="Want to design clean, modern interfaces for web apps without looking clunky."),
            WantedSkill(user_id=elena.id, skill_name="Adobe Lightroom Color Grading", category="Photography & Video", target_level="Beginner", notes="Want to edit vacation and travel photos with a moody, warm aesthetic."),
            WantedSkill(user_id=david.id, skill_name="Conversational Spanish", category="Languages", target_level="Beginner", notes="Preparing for a 3-month trek across Peru and Chile; need conversational basics."),
            WantedSkill(user_id=liam.id, skill_name="SEO & Content Strategy", category="Business & Marketing", target_level="Beginner", notes="Promoting my indie guitar music and acoustic sample packs online."),
            WantedSkill(user_id=maya.id, skill_name="Acoustic Guitar & Chords", category="Music & Audio", target_level="Beginner", notes="Complete beginner hoping to strum campfire songs and folk melodies.")
        ]
        db.session.add_all(wanted_data)
        db.session.commit()


        db.session.commit()

if __name__ == '__main__':
    seed_database()
