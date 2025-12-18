from flask import Blueprint, request, jsonify
from datetime import datetime

from app.models.event import Event
from app.models.enums import EventStatus
from app.repositories.event_repo import EventRepository
from app.utils.exceptions import ValidationException

events_api = Blueprint("events_api", __name__)

@events_api.route("/", methods=["GET"])
def list_events():
    events = EventRepository.list_all()
    return jsonify([
        {
            "id": e.id,
            "title": e.title,
            "status": e.status.value,
            "start_time": e.start_time.isoformat(),
            "end_time": e.end_time.isoformat()
        } for e in events
    ])

@events_api.route("/", methods=["POST"])
def create_event():
    data = request.json

    try:
        event = Event(
            title=data["title"],
            description=data.get("description"),
            start_time=datetime.fromisoformat(data["start_time"]),
            end_time=datetime.fromisoformat(data["end_time"]),
            status=EventStatus.SCHEDULED
        )
        EventRepository.create(event)
        return jsonify({"message": "Event created", "id": event.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@events_api.route("/<int:event_id>/status", methods=["PATCH"])
def update_status(event_id):
    event = EventRepository.get_by_id(event_id)
    if not event:
        return jsonify({"error": "Event not found"}), 404

    status = request.json.get("status")
    event.status = EventStatus(status)
    EventRepository.update(event)

    return jsonify({"message": "Status updated"})
