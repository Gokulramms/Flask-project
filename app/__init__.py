from flask import Flask
from app.config import Config
from app.extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register WEB routes
    from app.web.dashboard import dashboard_bp
    from app.web.events import events_bp
    from app.web.resources import resources_bp
    from app.web.allocations import allocations_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(events_bp, url_prefix="/events")
    app.register_blueprint(resources_bp, url_prefix="/resources")
    app.register_blueprint(allocations_bp, url_prefix="/allocations")

    # Register API routes
    from app.api.events_api import events_api
    from app.api.resources_api import resources_api
    from app.api.allocations_api import allocations_api
    from app.api.reports_api import reports_api

    app.register_blueprint(events_api, url_prefix="/api/events")
    app.register_blueprint(resources_api, url_prefix="/api/resources")
    app.register_blueprint(allocations_api, url_prefix="/api/allocations")
    app.register_blueprint(reports_api, url_prefix="/api/reports")

    @app.route("/health")
    def health():
        return {"status": "UP", "service": "EventScheduler-Pro"}

    return app
