from flask import Blueprint, render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from extensions import db
from app.models.notification import Notification

notification_bp = Blueprint('notifications', __name__)

@notification_bp.route('/')
@login_required
def notifications():
    items = current_user.notifications.order_by(Notification.created_at.desc()).all()
    return render_template('notifications/notifications.html', notifications=items)


@notification_bp.route('/read/<int:notification_id>', methods=['POST', 'GET'])
@login_required
def mark_read(notification_id):
    note = Notification.query.get_or_404(notification_id)
    if note.user_id != current_user.id:
        flash("Unauthorized", "danger")
        return redirect(url_for('notifications.notifications'))

    note.is_read = True
    db.session.commit()

    if note.link:
        return redirect(note.link)
    return redirect(url_for('notifications.notifications'))


@notification_bp.route('/read-all', methods=['POST'])
@login_required
def mark_all_read():
    current_user.notifications.filter_by(is_read=False).update({'is_read': True})
    db.session.commit()
    flash("All notifications marked as read.", "info")
    return redirect(url_for('notifications.notifications'))



@notification_bp.route('/api/unread-count')
@login_required
def unread_count_api():
    """Return JSON unread notification count for current user."""
    return jsonify({'unread_count': current_user.unread_notifications_count()})
