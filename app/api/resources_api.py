from flask import Blueprint, request, jsonify

from app.models.resource import Resource
from app.models.enums import ResourceType
from app.repositories.resource_repo import ResourceRepository

resources_api = Blueprint("resources_api", __name__)

@resources_api.route("/", methods=["GET"])
def list_resources():
    resources = ResourceRepository.list_all()
    return jsonify([
        {
            "id": r.id,
            "name": r.name,
            "type": r.type.value,
            "capacity": r.capacity,
            "is_active": r.is_active
        } for r in resources
    ])

@resources_api.route("/", methods=["POST"])
def create_resource():
    data = request.json

    resource = Resource(
        name=data["name"],
        type=ResourceType(data["type"]),
        capacity=data.get("capacity", 1)
    )
    ResourceRepository.create(resource)

    return jsonify({"message": "Resource created", "id": resource.id}), 201

@resources_api.route("/<int:resource_id>/toggle", methods=["PATCH"])
def toggle_resource(resource_id):
    resource = ResourceRepository.get_by_id(resource_id)
    if not resource:
        return jsonify({"error": "Resource not found"}), 404

    resource.is_active = not resource.is_active
    ResourceRepository.update(resource)

    return jsonify({"message": "Resource status toggled"})
