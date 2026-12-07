from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, flash, request, abort, jsonify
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


@admin_bp.route('/users')
@login_required
@admin_required
def users_list():
    q = request.args.get('q', '').strip()
    query = User.query
    if q:
        query = query.filter((User.username.ilike(f'%{q}%')) | (User.email.ilike(f'%{q}%')) | (User.full_name.ilike(f'%{q}%')))
    users = query.order_by(User.created_at.desc()).all()
    return render_template('admin/users_list.html', users=users, q=q)


@admin_bp.route('/users/toggle-active/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def toggle_user_active(user_id):
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash("You cannot deactivate your own administrative account.", "warning")
        return redirect(url_for('admin.users_list'))

    user.is_active = not user.is_active
    db.session.commit()
    status_str = "activated" if user.is_active else "deactivated (banned)"
    flash(f"User {user.username} has been {status_str}.", "info")
    return redirect(url_for('admin.users_list'))


@admin_bp.route('/users/toggle-role/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def toggle_user_role(user_id):
    user = User.query.get_or_404(user_id)
    if user.id == current_user.id:
        flash("You cannot alter your own admin privileges.", "warning")
        return redirect(url_for('admin.users_list'))

    user.role = 'learner' if user.role == 'admin' else 'admin'
    db.session.commit()
    flash(f"User {user.username} role switched to {user.role}.", "success")
    return redirect(url_for('admin.users_list'))


@admin_bp.route('/reports')
@login_required
@admin_required
def reports_list():
    reports = Report.query.order_by(Report.created_at.desc()).all()
    return render_template('admin/reports_list.html', reports=reports)


@admin_bp.route('/reports/status/<int:report_id>/<new_status>', methods=['POST'])
@login_required
@admin_required
def update_report_status(report_id, new_status):
    report = Report.query.get_or_404(report_id)
    if new_status in ['pending', 'reviewed', 'dismissed']:
        report.status = new_status
        db.session.commit()
        flash(f"Report #{report.id} marked as {new_status}.", "info")
    return redirect(url_for('admin.reports_list'))


@admin_bp.route('/skills')
@login_required
@admin_required
def skills_list():
    skills = UserSkill.query.order_by(UserSkill.created_at.desc()).all()
    return render_template('admin/skills_list.html', skills=skills)


@admin_bp.route('/api/summary')
@login_required
@admin_required
def api_summary():
    """Return platform KPI counts for administrators as JSON."""
    return jsonify({
        'total_users': User.query.count(),
        'active_skills': UserSkill.query.filter_by(is_active=True).count(),
        'total_requests': SkillRequest.query.count(),
        'completed_sessions': Session.query.filter_by(status='completed').count(),
        'pending_reports': Report.query.filter_by(status='pending').count(),
    })
