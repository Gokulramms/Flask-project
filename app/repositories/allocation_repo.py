from typing import List
from app.extensions import db
from app.models.allocation import Allocation

class AllocationRepository:

    @staticmethod
    def create(allocation: Allocation) -> Allocation:
        db.session.add(allocation)
        db.session.commit()
        return allocation

    @staticmethod
    def list_by_resource(resource_id: int) -> List[Allocation]:
        return Allocation.query.filter_by(resource_id=resource_id).all()

    @staticmethod
    def list_by_event(event_id: int) -> List[Allocation]:
        return Allocation.query.filter_by(event_id=event_id).all()
