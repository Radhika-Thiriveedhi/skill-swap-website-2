import os
import uuid
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from extensions import db
from app.models.user import User
from app.models.notification import Report
from app.forms.profile_forms import EditProfileForm, ChangePasswordForm, ReportUserForm

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/me')
@login_required
def my_profile():
    reviews = current_user.reviews_received.order_by(db.desc('created_at')).all()
    return render_template('profile/my_profile.html', user=current_user, reviews=reviews)


