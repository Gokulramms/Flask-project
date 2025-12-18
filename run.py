import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "true").lower() == "true"

    print("🚀 EventScheduler-Pro is running")
    print(f"🌐 http://{host}:{port}")

    app.run(host=host, port=port, debug=debug)
