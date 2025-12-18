from flask import Blueprint, request, jsonify
from datetime import datetime

from app.services.utilization_engine import UtilizationEngine
from app.services.analytics_engine import AnalyticsEngine

reports_api = Blueprint("reports_api", __name__)

@reports_api.route("/utilization", methods=["GET"])
def utilization_report():
    start = datetime.fromisoformat(request.args["start"])
    end = datetime.fromisoformat(request.args["end"])

    report = UtilizationEngine.generate(start, end)
    return jsonify(report)

@reports_api.route("/overview", methods=["GET"])
def system_overview():
    return jsonify(AnalyticsEngine.overview())
