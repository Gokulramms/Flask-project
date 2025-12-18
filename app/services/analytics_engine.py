from app.models.event import Event
from app.models.resource import Resource
from app.models.allocation import Allocation

class AnalyticsEngine:

    @staticmethod
    def overview():
        return {
            "total_events": Event.query.count(),
            "total_resources": Resource.query.count(),
            "total_allocations": Allocation.query.count()
        }

    @staticmethod
    def busiest_resource():
        resources = Resource.query.all()
        if not resources:
            return None

        return max(resources, key=lambda r: len(r.allocations))
