from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from app.models.skill_request import SkillRequest
from app.models.user import User
from app.forms.skill_forms import SkillRequestForm
from app.services.notification_service import NotificationService

request_bp = Blueprint('requests', __name__)

@request_bp.route('/send/<int:user_id>', methods=['GET', 'POST'])
@login_required
def send_request(user_id):
    receiver = User.query.get_or_404(user_id)
    if receiver.id == current_user.id:
        flash("You cannot send a skill exchange request to yourself.", "warning")
        return redirect(url_for('skills.explore_skills'))

    prefilled_skill = request.args.get('skill', '')
    form = SkillRequestForm()

    if request.method == 'GET' and prefilled_skill:
        form.requested_skill_name.data = prefilled_skill
        # If current user has offered skills, suggest their first offered skill
        first_offered = current_user.offered_skills.first()
        if first_offered:
            form.offered_skill_name.data = first_offered.skill_name

    if form.validate_on_submit():
        skill_request = SkillRequest(
            sender_id=current_user.id,
            receiver_id=receiver.id,
            offered_skill_name=form.offered_skill_name.data.strip(),
            requested_skill_name=form.requested_skill_name.data.strip(),
            message=form.message.data.strip(),
            status='pending'
        )
        db.session.add(skill_request)
        db.session.commit()

        # Send notification
        NotificationService.notify_request_sent(skill_request)
        flash(f"Your skill exchange proposal has been sent to {receiver.full_name}!", "success")
        return redirect(url_for('requests.sent_requests'))

    return render_template('requests/send_request.html', receiver=receiver, form=form)

