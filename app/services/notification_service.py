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
        sender = skill_request.sender
        receiver_id = skill_request.receiver_id
        title = "New Learning Request Received"
        message = f"{sender.full_name} sent you a skill exchange request: want to learn '{skill_request.requested_skill_name}' and offered '{skill_request.offered_skill_name}'."
        link = f"/requests/received"
        return cls.create_notification(receiver_id, title, message, link, notification_type='request')

    @classmethod
    def notify_request_status(cls, skill_request, action):
        receiver = skill_request.receiver
        sender_id = skill_request.sender_id
        title = f"Skill Request {action.capitalize()}"
        if action == 'accepted':
            message = f"Great news! {receiver.full_name} accepted your skill exchange request for '{skill_request.requested_skill_name}'. You can now schedule a session."
        else:
            message = f"{receiver.full_name} was unable to accept your request for '{skill_request.requested_skill_name}' at this time."
