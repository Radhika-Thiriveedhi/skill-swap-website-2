import os
from datetime import datetime, timedelta
from app import create_app
from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.review import Review
from app.models.notification import Notification, Report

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

        print("Seeding exchange requests, sessions, and reviews...")
        # 1. Accepted Request between Sarah & Marcus (Completed Session)
        req1 = SkillRequest(
            sender_id=sarah.id,
            receiver_id=marcus.id,
            requested_skill_name="Python Backend & Flask APIs",
            offered_skill_name="UI/UX Design & Figma",
            message="Hi Marcus! I saw you build Flask backends and need design help. I'm a lead designer at a studio and would love to exchange Figma guidance for Python tips!",
            status="accepted",
            response_message="Hi Sarah! That's literally the exact swap I was looking for. Accepted! Let's schedule a session."
        )
        db.session.add(req1)
        db.session.commit()

        # Session 1: Sarah teaches Marcus Figma (Completed)
        sess1 = Session(
            request_id=req1.id,
            mentor_id=sarah.id,
            learner_id=marcus.id,
            skill_name="UI/UX Design & Figma Fundamentals",
            scheduled_at=datetime.utcnow() - timedelta(days=5),
            duration_minutes=60,
            session_type="online",
            meeting_link_or_location="https://meet.google.com/abc-swap-figma",
            status="completed",
            notes="Covered Figma auto-layout, spacing rules, and reviewed Marcus's dashboard layout."
        )
        db.session.add(sess1)
        db.session.commit()

        # Review from Marcus for Sarah
        rev1 = Review(
            session_id=sess1.id,
            reviewer_id=marcus.id,
            reviewee_id=sarah.id,
            rating=5,
            tags="Patient, Highly Practical, Clear Explanations",
            comment="Sarah is an exceptional mentor. In just one hour, she completely revamped how I approach Figma layout grids and color hierarchies. My SaaS looks 10x more polished already."
        )
        db.session.add(rev1)

        # Session 2: Marcus teaches Sarah Python (Upcoming)
        sess2 = Session(
            request_id=req1.id,
            mentor_id=marcus.id,
            learner_id=sarah.id,
            skill_name="Python Automation & Scripting for Designers",
            scheduled_at=datetime.utcnow() + timedelta(days=2, hours=3),
            duration_minutes=60,
            session_type="online",
            meeting_link_or_location="https://meet.google.com/xyz-swap-python",
            status="scheduled",
            notes="We will write a small script to parse user interview CSV files into JSON."
        )
        db.session.add(sess2)

        # 2. Completed Session between Elena & David
        req2 = SkillRequest(
            sender_id=david.id,
            receiver_id=elena.id,
            requested_skill_name="Conversational Spanish",
            offered_skill_name="Adobe Lightroom Color Grading",
            message="Hola Elena! I am a commercial photographer traveling to Peru soon. I can teach you professional photo editing in Lightroom in exchange for Spanish practice!",
            status="accepted",
            response_message="¡Me parece genial! Let's do this exchange."
        )
        db.session.add(req2)
        db.session.commit()

        sess3 = Session(
            request_id=req2.id,
            mentor_id=elena.id,
            learner_id=david.id,
            skill_name="Conversational Spanish Travel Essentials",
            scheduled_at=datetime.utcnow() - timedelta(days=2),
            duration_minutes=60,
            session_type="online",
            meeting_link_or_location="https://meet.google.com/esp-swap-travel",
            status="completed",
            notes="Practiced airport, taxi, and café ordering dialogues in Spanish."
        )
        db.session.add(sess3)
        db.session.commit()

        rev2 = Review(
            session_id=sess3.id,
            reviewer_id=david.id,
            reviewee_id=elena.id,
            rating=5,
            tags="Super Friendly, Native Pronunciation, Encouraging",
            comment="Elena created a wonderfully supportive and low-pressure environment. I finally got over my fear of rolling the Spanish 'R'!"
        )
        db.session.add(rev2)

        # 3. Pending request from Liam to Maya
        req3 = SkillRequest(
            sender_id=liam.id,
            receiver_id=maya.id,
            requested_skill_name="SEO & Content Strategy",
            offered_skill_name="Acoustic Guitar & Chords",
            message="Hey Maya! I write instrumental music and need advice on how to structure an SEO content plan for my guitar tabs blog. Happy to teach you fingerpicking guitar in return!",
            status="pending"
        )
        db.session.add(req3)

        # Notifications
        n1 = Notification(
            user_id=sarah.id,
            title="Session Scheduled with Marcus",
            message="Marcus scheduled 'Python Automation' for this weekend. Check your calendar!",
            link=f"/sessions/{sess2.id}",
            notification_type="session"
        )
        n2 = Notification(
            user_id=maya.id,
            title="New Skill Proposal from Liam O'Connor",
            message="Liam wants to learn 'SEO & Content Strategy' and offered 'Acoustic Guitar'.",
            link="/requests/received",
            notification_type="request"
        )
        db.session.add_all([n1, n2])

        sample_report = Report(
            reporter_id=sarah.id,
            reported_user_id=liam.id,
            reason='No-Show / Unreliable',
            details='Sample moderation item for admin dashboard review verification.',
            status='pending'
        )
        db.session.add(sample_report)

        db.session.commit()
        print("SkillSwap database seeded successfully with realistic human profiles!")

if __name__ == '__main__':
    seed_database()
