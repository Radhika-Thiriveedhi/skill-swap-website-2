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

