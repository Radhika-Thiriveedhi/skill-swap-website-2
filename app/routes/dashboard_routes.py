from flask import Blueprint, render_template, jsonify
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
        status='pending'
    ).order_by(SkillRequest.created_at.desc()).limit(3).all()
    
    # My skills counts
    offered_count = current_user.offered_skills.count()
    wanted_count = current_user.wanted_skills.count()
    completed_sessions = current_user.completed_sessions_count()
    avg_rating = current_user.average_rating()
    reviews_count = current_user.total_reviews_count()
    milestones_done = sum([
        1 if current_user.bio else 0,
        1 if offered_count > 0 else 0,
        1 if wanted_count > 0 else 0,
        1 if completed_sessions > 0 else 0,
    ])
    progress_pct = int((milestones_done / 4) * 100)

    return render_template('dashboard/user_dashboard.html',
                           user=current_user,
                           recommended_matches=recommended_matches,
                           upcoming_sessions=upcoming_sessions,
                           pending_requests=pending_requests,
                           offered_count=offered_count,
                           wanted_count=wanted_count,
                           completed_sessions=completed_sessions,
                           avg_rating=avg_rating,
                           reviews_count=reviews_count,
                           progress_pct=progress_pct)



@dashboard_bp.route('/api/summary')
@login_required
def api_summary():
    """Return personal skill, request, and session stats as JSON."""
    pending_count = SkillRequest.query.filter_by(receiver_id=current_user.id, status='pending').count()
    return jsonify({
        'offered_skills': current_user.offered_skills.count(),
        'wanted_skills': current_user.wanted_skills.count(),
        'completed_sessions': current_user.completed_sessions_count(),
        'pending_requests': pending_count,
        'average_rating': current_user.average_rating(),
    })
