from flask import Blueprint, render_template, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from extensions import db
from app.models.session import Session
from app.models.review import Review
from app.forms.skill_forms import ReviewForm
from app.services.notification_service import NotificationService

review_bp = Blueprint('reviews', __name__)

@review_bp.route('/add/<int:session_id>', methods=['GET', 'POST'])
@login_required
def add_review(session_id):
    """Collect a verified 1-5 star review once a learning session is completed."""
    sess = Session.query.get_or_404(session_id)
    if current_user.id not in [sess.mentor_id, sess.learner_id]:
        flash("You can only review sessions you participated in.", "danger")
        return redirect(url_for('sessions.my_sessions'))

    if sess.status != 'completed':
        flash("Reviews can only be submitted once a session is marked completed.", "warning")
        return redirect(url_for('sessions.session_details', session_id=sess.id))

    # Check if already reviewed
    existing_review = Review.query.filter_by(session_id=sess.id, reviewer_id=current_user.id).first()
    if existing_review:
        flash("You have already submitted a review for this session.", "info")
        return redirect(url_for('sessions.session_details', session_id=sess.id))

    # Reviewee is the other person
    reviewee = sess.learner if current_user.id == sess.mentor_id else sess.mentor
    form = ReviewForm()

    if form.validate_on_submit():
        review = Review(
            session_id=sess.id,
            reviewer_id=current_user.id,
            reviewee_id=reviewee.id,
            rating=int(form.rating.data),
            tags=form.tags.data.strip() if form.tags.data else '',
            comment=form.comment.data.strip()
        )
        db.session.add(review)
        db.session.commit()

        NotificationService.notify_review_received(review)
        flash(f"Thank you! Your feedback for {reviewee.full_name} has been published.", "success")
        return redirect(url_for('profile.user_profile', username=reviewee.username))

    return render_template('reviews/add_review.html', form=form, session=sess, reviewee=reviewee)


@review_bp.route('/api/summary')
def api_summary():
    """Return total published reviews and platform average rating as JSON."""
    all_reviews = Review.query.all()
    total = len(all_reviews)
    avg = round(sum(r.rating for r in all_reviews) / total, 2) if total else 0.0
    return jsonify({'total_reviews': total, 'average_rating': avg})
