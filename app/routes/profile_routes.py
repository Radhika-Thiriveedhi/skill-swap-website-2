import os
import uuid
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app, send_from_directory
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
    """Render the signed-in user's profile and peer review summary."""
    reviews = current_user.reviews_received.order_by(db.desc('created_at')).all()
    return render_template('profile/my_profile.html', user=current_user, reviews=reviews)


@profile_bp.route('/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    form = EditProfileForm(obj=current_user)
    password_form = ChangePasswordForm()

    if form.validate_on_submit() and 'submit' in request.form:
        current_user.full_name = form.full_name.data.strip()
        current_user.location = form.location.data.strip() if form.location.data else ''
        current_user.bio = form.bio.data.strip() if form.bio.data else ''
        current_user.availability = form.availability.data

        # Handle avatar file upload
        if form.avatar_file.data:
            file = form.avatar_file.data
            ext = os.path.splitext(file.filename)[1].lower()
            unique_filename = f"user_{current_user.id}_{uuid.uuid4().hex[:8]}{ext}"
            os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
            file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(file_path)
            current_user.avatar = unique_filename

        db.session.commit()
        flash('Your profile details have been successfully updated!', 'success')
        return redirect(url_for('profile.my_profile'))

    return render_template('profile/edit_profile.html', form=form, password_form=password_form)


@profile_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    password_form = ChangePasswordForm()
    if password_form.validate_on_submit():
        if not current_user.check_password(password_form.current_password.data):
            flash('Your current password does not match.', 'danger')
            return redirect(url_for('profile.edit_profile'))
        
        current_user.set_password(password_form.new_password.data)
        db.session.commit()
        flash('Your password has been securely updated.', 'success')
        return redirect(url_for('profile.my_profile'))
    
    flash('Password update failed. Please check the requirements and try again.', 'danger')
    return redirect(url_for('profile.edit_profile'))


@profile_bp.route('/<username>')
def user_profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    reviews = user.reviews_received.order_by(db.desc('created_at')).all()
    report_form = ReportUserForm()
    return render_template('profile/user_profile.html', user=user, reviews=reviews, report_form=report_form)


@profile_bp.route('/report/<int:user_id>', methods=['POST'])
@login_required
def report_user(user_id):
    reported_user = User.query.get_or_404(user_id)
    if reported_user.id == current_user.id:
        flash("You cannot report your own profile.", "warning")
        return redirect(url_for('profile.my_profile'))

    form = ReportUserForm()
    if form.validate_on_submit():
        report = Report(
            reporter_id=current_user.id,
            reported_user_id=reported_user.id,
            reason=form.reason.data,
            details=form.details.data
        )
        db.session.add(report)
        db.session.commit()
        flash("Thank you for your report. Our community moderation team will review this promptly.", "info")
    else:
        flash("Could not submit report. Please fill in the required fields.", "danger")
        
    return redirect(url_for('profile.user_profile', username=reported_user.username))


@profile_bp.route('/avatar/<path:filename>')
def uploaded_avatar(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
