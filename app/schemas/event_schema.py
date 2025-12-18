from datetime import datetime

class EventSchema:
    """
    Defines how Event data is represented externally.
    """

    @staticmethod
    def serialize(event):
        return {
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "status": event.status.value,
            "start_time": event.start_time.isoformat(),
            "end_time": event.end_time.isoformat(),
            "created_at": event.created_at.isoformat(),
            "updated_at": event.updated_at.isoformat(),
            "duration_minutes": int(
                (event.end_time - event.start_time).total_seconds() / 60
            )
        }
