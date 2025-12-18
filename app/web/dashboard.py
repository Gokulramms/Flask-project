from flask import Blueprint, render_template
from app.services.analytics_engine import AnalyticsEngine
from app.repositories.event_repo import EventRepository

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/")
def index():
    metrics = AnalyticsEngine.overview()
    upcoming_events = EventRepository.list_upcoming()

    return render_template(
        "dashboard/index.html",
        metrics=metrics,
        upcoming_events=upcoming_events
    )
