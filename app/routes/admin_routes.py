from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, Skill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.notification import Report

admin_bp = Blueprint('admin', __name__)

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Administrator privileges required to access this resource.", "danger")
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    total_users = User.query.count()
    active_skills = UserSkill.query.filter_by(is_active=True).count()
    total_requests = SkillRequest.query.count()
    completed_sessions = Session.query.filter_by(status='completed').count()
    pending_reports = Report.query.filter_by(status='pending').count()

    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_reports = Report.query.order_by(Report.created_at.desc()).limit(5).all()
    recent_sessions = Session.query.order_by(Session.created_at.desc()).limit(5).all()

    return render_template('dashboard/admin_dashboard.html',
                           total_users=total_users,
                           active_skills=active_skills,
                           total_requests=total_requests,
                           completed_sessions=completed_sessions,
                           pending_reports=pending_reports,
                           recent_users=recent_users,
                           recent_reports=recent_reports,
                           recent_sessions=recent_sessions)

