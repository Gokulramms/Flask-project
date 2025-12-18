from datetime import datetime
from app.extensions import db
from app.models.enums import ResourceType

class Resource(db.Model):
    __tablename__ = "resources"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), nullable=False, index=True)
    type = db.Column(db.Enum(ResourceType), nullable=False, index=True)

    capacity = db.Column(db.Integer, default=1)
    is_active = db.Column(db.Boolean, default=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    allocations = db.relationship(
        "Allocation",
        back_populates="resource",
        cascade="all, delete-orphan"
    )

    # ==========================
    # DOMAIN BEHAVIOR
    # ==========================
    def disable(self):
        self.is_active = False

    def enable(self):
        self.is_active = True

    def __repr__(self):
        return f"<Resource {self.name} ({self.type})>"
