from datetime import timedelta
from app.models.resource import Resource

class UtilizationEngine:
    """
    Computes utilization metrics for reporting.
    """

    @staticmethod
    def generate(start_date, end_date):
        report = []

        for resource in Resource.query.all():
            total_minutes = 0
            upcoming = []

            for alloc in resource.allocations:
                event = alloc.event

                if event.start_time >= start_date and event.end_time <= end_date:
                    duration = (event.end_time - event.start_time).total_seconds() / 60
                    total_minutes += duration

                    upcoming.append({
                        "event": event.title,
                        "start": event.start_time,
                        "end": event.end_time
                    })

            report.append({
                "resource": resource.name,
                "type": resource.type.value,
                "total_hours": round(total_minutes / 60, 2),
                "upcoming_bookings": upcoming
            })

        return report
