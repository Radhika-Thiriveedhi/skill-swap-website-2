from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request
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

