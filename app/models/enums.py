from enum import Enum

class ResourceType(str, Enum):
    ROOM = "room"
    INSTRUCTOR = "instructor"
    EQUIPMENT = "equipment"


class EventStatus(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AuditAction(str, Enum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    ALLOCATE = "allocate"
