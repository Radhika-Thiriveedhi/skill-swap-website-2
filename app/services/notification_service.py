from extensions import db
from app.models.notification import Notification

class NotificationService:
    @staticmethod
    def create_notification(user_id, title, message, link='', notification_type='system'):
        """Creates an in-app notification for the specified user."""
        notification = Notification(
            user_id=user_id,
            title=title,
            message=message,
            link=link,
            notification_type=notification_type
        )
        db.session.add(notification)
        db.session.commit()
        return notification

    @classmethod
    def notify_request_sent(cls, skill_request):
        """Notify recipient when a new skill exchange request arrives."""
        sender = skill_request.sender
        receiver_id = skill_request.receiver_id
        title = "New Learning Request Received"
        message = f"{sender.full_name} sent you a skill exchange request: want to learn '{skill_request.requested_skill_name}' and offered '{skill_request.offered_skill_name}'."
        link = f"/requests/received"
        return cls.create_notification(receiver_id, title, message, link, notification_type='request')

    @classmethod
    def notify_request_status(cls, skill_request, action):
        """Send status notification to request sender when recipient accepts or rejects."""
        receiver = skill_request.receiver
        sender_id = skill_request.sender_id
        title = f"Skill Request {action.capitalize()}"
        if action == 'accepted':
            message = f"Great news! {receiver.full_name} accepted your skill exchange request for '{skill_request.requested_skill_name}'. You can now schedule a session."
        else:
            message = f"{receiver.full_name} was unable to accept your request for '{skill_request.requested_skill_name}' at this time."
        link = f"/requests/sent"
        return cls.create_notification(sender_id, title, message, link, notification_type='request')

    @classmethod
    def notify_session_scheduled(cls, session, scheduled_by):
        other_user = session.learner if scheduled_by.id == session.mentor_id else session.mentor
        title = "New Learning Session Scheduled"
        dt_str = session.scheduled_at.strftime('%b %d, %Y at %I:%M %p')
        message = f"{scheduled_by.full_name} scheduled a '{session.skill_name}' session for {dt_str}."
        link = f"/sessions/{session.id}"
        return cls.create_notification(other_user.id, title, message, link, notification_type='session')

    @classmethod
    def notify_session_completed(cls, session):
        # Notify both mentor and learner to leave feedback
        title = "Session Completed - Leave a Review"
        message_mentor = f"Your session on '{session.skill_name}' with {session.learner.full_name} is marked as completed! Share your feedback."
        message_learner = f"Your session on '{session.skill_name}' with {session.mentor.full_name} is marked as completed! Rate your learning experience."
        
        cls.create_notification(session.mentor_id, title, message_mentor, f"/reviews/add/{session.id}", notification_type='review')
        cls.create_notification(session.learner_id, title, message_learner, f"/reviews/add/{session.id}", notification_type='review')

    @classmethod
    def notify_review_received(cls, review):
        reviewer = review.reviewer
        title = f"New Review ({review.rating} Stars) from {reviewer.full_name}"
        message = f"{reviewer.full_name} left a review: \"{review.comment[:60]}...\""
        link = f"/profile/{review.reviewee.username}"
        return cls.create_notification(review.reviewee_id, title, message, link, notification_type='review')
