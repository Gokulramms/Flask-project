from datetime import datetime
from app.extensions import db
from app.models.enums import EventStatus

class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False, index=True)
    description = db.Column(db.Text)

    start_time = db.Column(db.DateTime, nullable=False, index=True)
    end_time = db.Column(db.DateTime, nullable=False, index=True)

    status = db.Column(
        db.Enum(EventStatus),
        default=EventStatus.DRAFT,
        nullable=False
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    allocations = db.relationship(
        "Allocation",
        back_populates="event",
        cascade="all, delete-orphan"
    )

    # ==========================
    # DOMAIN BEHAVIOR
    # ==========================
    def duration_minutes(self):
        return int((self.end_time - self.start_time).total_seconds() / 60)

    def mark_scheduled(self):
        self.status = EventStatus.SCHEDULED

    def is_active(self):
        return self.status == EventStatus.SCHEDULED

    def __repr__(self):
        return f"<Event {self.title} ({self.start_time} → {self.end_time})>"
