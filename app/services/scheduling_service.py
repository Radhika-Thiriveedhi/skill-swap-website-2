from datetime import datetime
from extensions import db
from app.models.session import Session
from app.services.notification_service import NotificationService

class SchedulingService:
    @staticmethod
    def schedule_session(mentor_id, learner_id, skill_name, scheduled_at, duration_minutes=60, 
                         session_type='online', meeting_link_or_location='Google Meet', notes='', 
                         request_id=None, scheduled_by_user=None):
        """
        Creates and validates a new peer learning session.
        """
        if scheduled_at < datetime.utcnow():
            raise ValueError("Session date and time cannot be in the past.")

        session = Session(
            request_id=request_id,
            mentor_id=mentor_id,
            learner_id=learner_id,
            skill_name=skill_name,
            scheduled_at=scheduled_at,
            duration_minutes=duration_minutes,
            session_type=session_type,
            meeting_link_or_location=meeting_link_or_location,
            notes=notes,
            status='scheduled'
        )
        db.session.add(session)
        db.session.commit()

        if scheduled_by_user:
            NotificationService.notify_session_scheduled(session, scheduled_by_user)

        return session
