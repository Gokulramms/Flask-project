import pytest
from datetime import datetime, timedelta

from app.models.event import Event
from app.models.resource import Resource
from app.models.allocation import Allocation
from app.extensions import db
from app.services.scheduling_engine import SchedulingEngine

def test_successful_allocation(app):
    with app.app_context():
        event = Event(
            title="Test Event",
            start_time=datetime.now(),
            end_time=datetime.now() + timedelta(hours=2)
        )
        resource = Resource(name="Room A", type="room")

        db.session.add_all([event, resource])
        db.session.commit()

        SchedulingEngine.validate_allocation(resource, event)
        allocation = Allocation(event=event, resource=resource)

        db.session.add(allocation)
        db.session.commit()

        assert allocation.id is not None
