from typing import List, Optional
from app.extensions import db
from app.models.event import Event
from app.models.enums import EventStatus

class EventRepository:

    @staticmethod
    def create(event: Event) -> Event:
        db.session.add(event)
        db.session.commit()
        return event

    @staticmethod
    def get_by_id(event_id: int) -> Optional[Event]:
        return Event.query.get(event_id)

    @staticmethod
    def list_all() -> List[Event]:
        return Event.query.order_by(Event.start_time).all()

    @staticmethod
    def list_upcoming(limit: int = 5) -> List[Event]:
        return (
            Event.query
            .filter(Event.status == EventStatus.SCHEDULED)
            .order_by(Event.start_time)
            .limit(limit)
            .all()
        )

    @staticmethod
    def update(event: Event) -> Event:
        db.session.commit()
        return event

    @staticmethod
    def delete(event: Event):
        db.session.delete(event)
        db.session.commit()
