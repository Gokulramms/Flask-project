class AllocationSchema:
    """
    Allocation serialization for APIs & analytics.
    """

    @staticmethod
    def serialize(allocation):
        return {
            "id": allocation.id,
            "event_id": allocation.event.id,
            "event_title": allocation.event.title,
            "resource_id": allocation.resource.id,
            "resource_name": allocation.resource.name,
            "created_at": allocation.created_at.isoformat()
        }
