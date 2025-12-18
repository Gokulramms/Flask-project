from app.services.conflict_engine import ConflictEngine
from app.utils.exceptions import ValidationException

class SchedulingEngine:
    """
    Determines whether an allocation is allowed.
    """

    @staticmethod
    def validate_allocation(resource, event):
        if not resource.is_active:
            raise ValidationException("Resource is inactive")

        if event.start_time >= event.end_time:
            raise ValidationException("Invalid event time window")

        # Conflict check
        ConflictEngine.check_resource_conflict(
            resource_id=resource.id,
            start_time=event.start_time,
            end_time=event.end_time,
            exclude_event_id=event.id
        )
