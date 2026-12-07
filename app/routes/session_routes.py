from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from extensions import db
from app.models.session import Session
from app.models.skill_request import SkillRequest
from app.models.user import User
from app.forms.skill_forms import ScheduleSessionForm
from app.services.scheduling_service import SchedulingService

session_bp = Blueprint('sessions', __name__)

@session_bp.route('/')
@login_required
def my_sessions():
    upcoming = Session.query.filter(
        ((Session.mentor_id == current_user.id) | (Session.learner_id == current_user.id)),
        Session.status == 'scheduled'
    ).order_by(Session.scheduled_at.asc()).all()

    completed = Session.query.filter(
        ((Session.mentor_id == current_user.id) | (Session.learner_id == current_user.id)),
        Session.status == 'completed'
    ).order_by(Session.scheduled_at.desc()).all()

    cancelled = Session.query.filter(
        ((Session.mentor_id == current_user.id) | (Session.learner_id == current_user.id)),
        Session.status == 'cancelled'
    ).order_by(Session.scheduled_at.desc()).all()

    return render_template('sessions/my_sessions.html',
                           upcoming=upcoming,
                           completed=completed,
                           cancelled=cancelled)


@session_bp.route('/schedule', methods=['GET', 'POST'])
@login_required
def schedule_session():
    request_id = request.args.get('request_id', type=int)
    partner_id = request.args.get('partner_id', type=int)
    skill_name = request.args.get('skill', '')

    skill_req = None
    partner = None

    if request_id:
        skill_req = db.session.get(SkillRequest, request_id)
        if skill_req:
            partner = skill_req.sender if skill_req.receiver_id == current_user.id else skill_req.receiver
            if not skill_name:
                skill_name = skill_req.requested_skill_name

    if not partner and partner_id:
        partner = db.session.get(User, partner_id)

    form = ScheduleSessionForm()

    if request.method == 'GET':
        if skill_name:
            form.skill_name.data = skill_name

    if form.validate_on_submit():
        target_partner_id = request.form.get('partner_id', type=int) or (partner.id if partner else None)
        if not target_partner_id:
            flash("Please specify a valid learning partner for this session.", "danger")
            return redirect(url_for('sessions.my_sessions'))

        target_partner = User.query.get_or_404(target_partner_id)

        # Decide roles: current_user or partner as mentor
        role = request.form.get('my_role', 'mentor')
        mentor_id = current_user.id if role == 'mentor' else target_partner.id
        learner_id = target_partner.id if role == 'mentor' else current_user.id

        try:
            session = SchedulingService.schedule_session(
                mentor_id=mentor_id,
                learner_id=learner_id,
                skill_name=form.skill_name.data.strip(),
                scheduled_at=form.scheduled_at.data,
                duration_minutes=int(form.duration_minutes.data),
                session_type=form.session_type.data,
                meeting_link_or_location=form.meeting_link_or_location.data.strip(),
                notes=form.notes.data.strip() if form.notes.data else '',
                request_id=request_id,
                scheduled_by_user=current_user
            )
            flash(f"Learning session confirmed for {session.scheduled_at.strftime('%b %d, %Y at %I:%M %p')}!", "success")
            return redirect(url_for('sessions.session_details', session_id=session.id))
        except ValueError as e:
            flash(str(e), "danger")

    return render_template('sessions/schedule_session.html', form=form, partner=partner, skill_req=skill_req)


@session_bp.route('/<int:session_id>')
@login_required
def session_details(session_id):
    sess = Session.query.get_or_404(session_id)
    if current_user.id not in [sess.mentor_id, sess.learner_id] and not current_user.is_admin:
        flash("You are not authorized to view this session.", "danger")
        return redirect(url_for('sessions.my_sessions'))
    
    # Check if current user has already reviewed this session
    has_reviewed = sess.reviews.filter_by(reviewer_id=current_user.id).first() is not None
    other_user = sess.learner if current_user.id == sess.mentor_id else sess.mentor

    return render_template('sessions/session_details.html', session=sess, has_reviewed=has_reviewed, other_user=other_user)


@session_bp.route('/complete/<int:session_id>', methods=['POST'])
@login_required
def complete_session(session_id):
    sess = Session.query.get_or_404(session_id)
    if current_user.id not in [sess.mentor_id, sess.learner_id]:
        flash("Unauthorized action.", "danger")
        return redirect(url_for('sessions.my_sessions'))

    SchedulingService.complete_session(sess)
    flash("Session marked as completed! Don't forget to share feedback.", "success")
    return redirect(url_for('reviews.add_review', session_id=sess.id))


@session_bp.route('/cancel/<int:session_id>', methods=['POST'])
@login_required
def cancel_session(session_id):
    sess = Session.query.get_or_404(session_id)
    if current_user.id not in [sess.mentor_id, sess.learner_id] and not current_user.is_admin:
        flash("Unauthorized action.", "danger")
        return redirect(url_for('sessions.my_sessions'))

    SchedulingService.cancel_session(sess, cancelled_by_user=current_user)
    flash("Session has been cancelled.", "info")
    return redirect(url_for('sessions.my_sessions'))


@session_bp.route('/api/summary')
@login_required
def api_summary():
    """Return upcoming, completed, and cancelled session counts as JSON."""
    base = Session.query.filter((Session.mentor_id == current_user.id) | (Session.learner_id == current_user.id))
    return jsonify({
        'upcoming': base.filter(Session.status == 'scheduled').count(),
        'completed': base.filter(Session.status == 'completed').count(),
        'cancelled': base.filter(Session.status == 'cancelled').count(),
    })
