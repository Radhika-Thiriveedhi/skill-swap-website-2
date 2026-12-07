from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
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
        existing_pending = SkillRequest.query.filter_by(
            sender_id=current_user.id,
            receiver_id=receiver.id,
            requested_skill_name=form.requested_skill_name.data.strip(),
            status='pending'
        ).first()
        if existing_pending:
            flash('You already have a pending request with this user for that skill.', 'warning')
            return redirect(url_for('requests.sent_requests'))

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


@request_bp.route('/sent')
@login_required
def sent_requests():
    requests = current_user.sent_requests.order_by(SkillRequest.created_at.desc()).all()
    return render_template('requests/sent_requests.html', requests=requests)


@request_bp.route('/received')
@login_required
def received_requests():
    requests = current_user.received_requests.order_by(SkillRequest.created_at.desc()).all()
    return render_template('requests/received_requests.html', requests=requests)


@request_bp.route('/<int:request_id>')
@login_required
def request_details(request_id):
    skill_request = SkillRequest.query.get_or_404(request_id)
    if current_user.id not in [skill_request.sender_id, skill_request.receiver_id] and not current_user.is_admin:
        flash("You do not have access to view this request.", "danger")
        return redirect(url_for('dashboard.user_dashboard'))
    return render_template('requests/request_details.html', req=skill_request)


@request_bp.route('/respond/<int:request_id>/<action>', methods=['POST'])
@login_required
def respond_request(request_id, action):
    skill_request = SkillRequest.query.get_or_404(request_id)
    if skill_request.receiver_id != current_user.id:
        flash("Only the recipient can respond to this request.", "danger")
        return redirect(url_for('requests.received_requests'))

    if action not in ['accept', 'reject']:
        flash("Invalid action.", "warning")
        return redirect(url_for('requests.received_requests'))

    new_status = 'accepted' if action == 'accept' else 'rejected'
    skill_request.status = new_status
    response_msg = request.form.get('response_message', '').strip()
    if response_msg:
        skill_request.response_message = response_msg

    db.session.commit()
    NotificationService.notify_request_status(skill_request, new_status)

    if new_status == 'accepted':
        flash(f"Request accepted! You and {skill_request.sender.full_name} can now schedule your learning session.", "success")
        return redirect(url_for('sessions.schedule_session', request_id=skill_request.id))
    else:
        flash("Request rejected.", "info")
        return redirect(url_for('requests.received_requests'))


@request_bp.route('/cancel/<int:request_id>', methods=['POST'])
@login_required
def cancel_request(request_id):
    skill_request = SkillRequest.query.get_or_404(request_id)
    if skill_request.sender_id != current_user.id:
        flash("You can only cancel requests you sent.", "danger")
        return redirect(url_for('requests.sent_requests'))

    skill_request.status = 'cancelled'
    db.session.commit()
    flash("Exchange request cancelled.", "info")
    return redirect(url_for('requests.sent_requests'))


@request_bp.route('/api/summary')
@login_required
def api_summary():
    """Return sent/received request counts for the signed-in user as JSON."""
    return jsonify({
        'sent_total': current_user.sent_requests.count(),
        'received_total': current_user.received_requests.count(),
        'received_pending': current_user.received_requests.filter_by(status='pending').count(),
        'accepted_total': SkillRequest.query.filter(
            ((SkillRequest.sender_id == current_user.id) | (SkillRequest.receiver_id == current_user.id)),
            SkillRequest.status == 'accepted',
        ).count(),
    })
