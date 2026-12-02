from app.routes.auth_routes import auth_bp
from app.routes.dashboard_routes import dashboard_bp
from app.routes.profile_routes import profile_bp
from app.routes.skill_routes import skill_bp
from app.routes.request_routes import request_bp
from app.routes.session_routes import session_bp
from app.routes.review_routes import review_bp
from app.routes.notification_routes import notification_bp
from app.routes.admin_routes import admin_bp
from app.routes.main_routes import main_bp

__all__ = [
    'auth_bp',
    'dashboard_bp',
    'profile_bp',
    'skill_bp',
    'request_bp',
    'session_bp',
    'review_bp',
    'notification_bp',
    'admin_bp',
    'main_bp'
]
