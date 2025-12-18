import pytest
from datetime import datetime, timedelta

from app.models.event import Event
from app.models.resource import Resource
from app.models.allocation import Allocation
from app.extensions import db
from app.services.conflict_engine import ConflictEngine
from app.utils.exceptions import ConflictException

def test_resource_conflict(app):
    with app.app_context():
        start = datetime.now()
        end = start + timedelta(hours=2)

        event1 = Event(title="Event 1", start_time=start, end_time=end)
        event2 = Event(title="Event 2", start_time=start, end_time=end)

        resource = Resource(name="Projector", type="equipment")

        db.session.add_all([event1, event2, resource])
        db.session.commit()

        allocation = Allocation(event=event1, resource=resource)
        db.session.add(allocation)
        db.session.commit()

        with pytest.raises(ConflictException):
            ConflictEngine.check_resource_conflict(
                resource.id,
                event2.start_time,
                event2.end_time
            )
