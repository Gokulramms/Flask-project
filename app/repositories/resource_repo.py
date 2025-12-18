from typing import List, Optional
from app.extensions import db
from app.models.resource import Resource

class ResourceRepository:

    @staticmethod
    def create(resource: Resource) -> Resource:
        db.session.add(resource)
        db.session.commit()
        return resource

    @staticmethod
    def get_by_id(resource_id: int) -> Optional[Resource]:
        return Resource.query.get(resource_id)

    @staticmethod
    def list_active() -> List[Resource]:
        return Resource.query.filter_by(is_active=True).all()

    @staticmethod
    def list_all() -> List[Resource]:
        return Resource.query.order_by(Resource.name).all()

    @staticmethod
    def update(resource: Resource) -> Resource:
        db.session.commit()
        return resource
