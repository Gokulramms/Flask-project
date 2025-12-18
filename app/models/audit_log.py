from datetime import datetime
from app.extensions import db
from app.models.enums import AuditAction

class AuditLog(db.Model):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)

    entity = db.Column(db.String(50), nullable=False)
    entity_id = db.Column(db.Integer, nullable=False)

    action = db.Column(db.Enum(AuditAction), nullable=False)
    message = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Audit {self.entity}:{self.entity_id} {self.action}>"
