class ResourceSchema:
    """
    External representation of Resource entity.
    """

    @staticmethod
    def serialize(resource):
        return {
            "id": resource.id,
            "name": resource.name,
            "type": resource.type.value,
            "capacity": resource.capacity,
            "is_active": resource.is_active,
            "allocation_count": len(resource.allocations)
        }
