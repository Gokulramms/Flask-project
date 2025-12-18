from flask import Blueprint, render_template, request, redirect, url_for

from app.models.allocation import Allocation
from app.repositories.event_repo import EventRepository
from app.repositories.resource_repo import ResourceRepository
from app.repositories.allocation_repo import AllocationRepository
from app.services.scheduling_engine import SchedulingEngine
from app.utils.exceptions import ConflictException, ValidationException

allocations_bp = Blueprint("allocations", __name__)

@allocations_bp.route("/allocate", methods=["GET", "POST"])
def allocate():
    events = EventRepository.list_all()
    resources = ResourceRepository.list_active()

    if request.method == "POST":
        event = EventRepository.get_by_id(int(request.form["event_id"]))
        resource = ResourceRepository.get_by_id(int(request.form["resource_id"]))

        try:
            SchedulingEngine.validate_allocation(resource, event)
            allocation = Allocation(event=event, resource=resource)
            AllocationRepository.create(allocation)
            return redirect(url_for("dashboard.index"))

        except (ConflictException, ValidationException) as e:
            return render_template(
                "allocations/conflicts.html",
                error=str(e)
            )

    return render_template(
        "allocations/allocate.html",
        events=events,
        resources=resources
    )
