from flask import Blueprint, request, jsonify

from app.models.allocation import Allocation
from app.repositories.event_repo import EventRepository
from app.repositories.resource_repo import ResourceRepository
from app.repositories.allocation_repo import AllocationRepository
from app.services.scheduling_engine import SchedulingEngine
from app.utils.exceptions import ConflictException, ValidationException

allocations_api = Blueprint("allocations_api", __name__)

@allocations_api.route("/", methods=["POST"])
def allocate_resource():
    data = request.json

    event = EventRepository.get_by_id(data["event_id"])
    resource = ResourceRepository.get_by_id(data["resource_id"])

    if not event or not resource:
        return jsonify({"error": "Invalid event or resource"}), 400

    try:
        SchedulingEngine.validate_allocation(resource, event)
        allocation = Allocation(event=event, resource=resource)
        AllocationRepository.create(allocation)
        return jsonify({"message": "Resource allocated"}), 201

    except ConflictException as e:
        return jsonify({"error": str(e)}), 409

    except ValidationException as e:
        return jsonify({"error": str(e)}), 400
