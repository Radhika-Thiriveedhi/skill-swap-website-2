import os
from app import create_app
from extensions import db
from app.models.user import User
from app.models.skill import Skill, UserSkill, WantedSkill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.review import Review
from app.models.notification import Notification, Report

app = create_app(os.getenv('FLASK_CONFIG', 'default'))

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'User': User,
        'Skill': Skill,
        'UserSkill': UserSkill,
        'WantedSkill': WantedSkill,
        'SkillRequest': SkillRequest,
        'Session': Session,
        'Review': Review,
        'Notification': Notification,
        'Report': Report
    }

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
