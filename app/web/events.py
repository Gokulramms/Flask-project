from flask import Blueprint, render_template, request, redirect, url_for
from datetime import datetime

from app.models.event import Event
from app.models.enums import EventStatus
from app.repositories.event_repo import EventRepository

events_bp = Blueprint("events", __name__)

@events_bp.route("/")
def list_events():
    events = EventRepository.list_all()
    return render_template("events/list.html", events=events)

@events_bp.route("/create", methods=["GET", "POST"])
def create_event():
    if request.method == "POST":
        event = Event(
            title=request.form["title"],
            description=request.form.get("description"),
            start_time=datetime.fromisoformat(request.form["start_time"]),
            end_time=datetime.fromisoformat(request.form["end_time"]),
            status=EventStatus.SCHEDULED
        )
        EventRepository.create(event)
        return redirect(url_for("events.list_events"))

    return render_template("events/create.html")

@events_bp.route("/<int:event_id>/cancel")
def cancel_event(event_id):
    event = EventRepository.get_by_id(event_id)
    if event:
        event.cancel()
        EventRepository.update(event)
    return redirect(url_for("events.list_events"))
