from app.extensions import db
from app.models.audit_log import AuditLog

class AuditEngine:
    """
    Centralized audit logging engine.
    Used to track important system actions.
    """

    @staticmethod
    def log(entity_type: str, entity_id: int, action: str, message: str = ""):
        audit = AuditLog(
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            message=message
        )
        db.session.add(audit)
        db.session.commit()

    @staticmethod
    def log_event(event, action: str, message: str = ""):
        AuditEngine.log(
            entity_type="Event",
            entity_id=event.id,
            action=action,
            message=message
        )

    @staticmethod
    def log_resource(resource, action: str, message: str = ""):
        AuditEngine.log(
            entity_type="Resource",
            entity_id=resource.id,
            action=action,
            message=message
        )

    @staticmethod
    def log_allocation(allocation, action: str, message: str = ""):
        AuditEngine.log(
            entity_type="Allocation",
            entity_id=allocation.id,
            action=action,
            message=message
        )
