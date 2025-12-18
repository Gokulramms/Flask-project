from app.repositories.allocation_repo import AllocationRepository
from app.utils.exceptions import ConflictException

class ConflictEngine:
    """
    Responsible ONLY for detecting conflicts.
    """

    @staticmethod
    def check_resource_conflict(resource_id, start_time, end_time, exclude_event_id=None):
        allocations = AllocationRepository.list_by_resource(resource_id)

        for alloc in allocations:
            event = alloc.event

            if exclude_event_id and event.id == exclude_event_id:
                continue

            # Overlap logic (correct for all edge cases)
            if max(event.start_time, start_time) < min(event.end_time, end_time):
                raise ConflictException(
                    f"Resource already booked for event '{event.title}' "
                    f"({event.start_time} → {event.end_time})"
                )
