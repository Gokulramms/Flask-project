from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy(
    session_options={
        "autoflush": False,
        "expire_on_commit": False
    }
)

migrate = Migrate()
