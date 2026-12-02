from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.skill import UserSkill, WantedSkill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.review import Review
from app.services.matching_service import MatchingService

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
@login_required
def user_dashboard():
    # Smart skill matches
    recommended_matches = MatchingService.get_matches_for_user(current_user, limit=4)
    
    # Active & upcoming sessions
    upcoming_sessions = Session.query.filter(
        ((Session.mentor_id == current_user.id) | (Session.learner_id == current_user.id)),
        Session.status == 'scheduled'
    ).order_by(Session.scheduled_at.asc()).limit(3).all()
    
    # Pending incoming requests
    pending_requests = SkillRequest.query.filter_by(
        receiver_id=current_user.id,
