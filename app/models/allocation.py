from datetime import datetime
from app.extensions import db

class Allocation(db.Model):
    __tablename__ = "allocations"

    id = db.Column(db.Integer, primary_key=True)

    event_id = db.Column(
        db.Integer,
        db.ForeignKey("events.id", ondelete="CASCADE"),
        nullable=False
    )

    resource_id = db.Column(
        db.Integer,
        db.ForeignKey("resources.id", ondelete="CASCADE"),
        nullable=False
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    event = db.relationship("Event", back_populates="allocations")
    resource = db.relationship("Resource", back_populates="allocations")

    __table_args__ = (
        db.UniqueConstraint(
            "event_id",
            "resource_id",
            name="uq_event_resource"
        ),
    )

    def __repr__(self):
        return f"<Allocation Event:{self.event_id} Resource:{self.resource_id}>"
