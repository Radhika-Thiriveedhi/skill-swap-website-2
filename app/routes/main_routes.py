from flask import Blueprint, render_template, jsonify
from flask_login import current_user
from app.models.user import User
from app.models.skill import UserSkill
from app.models.session import Session
from app.services.matching_service import MatchingService

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Render the public landing page with featured skills, platform stats, and peer matches."""
    # Featured skill listings
    featured_skills = UserSkill.query.join(User).filter(
        User.is_active == True, UserSkill.is_active == True
    ).order_by(UserSkill.created_at.desc()).limit(6).all()
    
    # Platform counts
    stats = {
        'members': User.query.filter_by(is_active=True).count(),
        'skills': UserSkill.query.filter_by(is_active=True).count(),
        'sessions': Session.query.filter_by(status='completed').count()
    }

    # If logged in, provide a few recommendations
    matches = []
    if current_user.is_authenticated:
        matches = MatchingService.get_matches_for_user(current_user, limit=3)

    return render_template('index.html', featured_skills=featured_skills, stats=stats, matches=matches)


@main_bp.route('/about')
def about():
    """Render the platform mission and how-it-works page."""
    return render_template('about.html')



@main_bp.route('/health')
def health():
    """Health check endpoint returning service status."""
    return jsonify({'status': 'ok', 'service': 'SkillSwap'}), 200



@main_bp.route('/api/stats')
def api_stats():
    """Return live platform member, skill, and completed session counts."""
    return jsonify({
        'members': User.query.filter_by(is_active=True).count(),
        'skills': UserSkill.query.filter_by(is_active=True).count(),
        'completed_sessions': Session.query.filter_by(status='completed').count(),
    })
