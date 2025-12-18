from datetime import datetime, timedelta

from app.models.event import Event
from app.models.resource import Resource
from app.models.allocation import Allocation
from app.extensions import db
from app.services.utilization_engine import UtilizationEngine

def test_utilization_report(app):
    with app.app_context():
        start = datetime.now()
        end = start + timedelta(hours=3)

        resource = Resource(name="Lab", type="room")
        event = Event(
            title="Workshop",
            start_time=start,
            end_time=end
        )

        db.session.add_all([resource, event])
        db.session.commit()

        allocation = Allocation(event=event, resource=resource)
        db.session.add(allocation)
        db.session.commit()

        report = UtilizationEngine.generate(start, end)

        assert report[0]["total_hours"] == 3.0
