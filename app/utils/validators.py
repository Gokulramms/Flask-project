from datetime import timedelta
from app.utils.constants import (
    MIN_EVENT_DURATION_MINUTES,
    MAX_EVENT_DURATION_HOURS
)
from app.utils.exceptions import ValidationException

def validate_event_time(start_time, end_time):
    if start_time >= end_time:
        raise ValidationException("Start time must be before end time")

    duration = end_time - start_time

    if duration < timedelta(minutes=MIN_EVENT_DURATION_MINUTES):
        raise ValidationException(
            f"Event must be at least {MIN_EVENT_DURATION_MINUTES} minutes long"
        )

    if duration > timedelta(hours=MAX_EVENT_DURATION_HOURS):
        raise ValidationException(
            f"Event cannot exceed {MAX_EVENT_DURATION_HOURS} hours"
        )
