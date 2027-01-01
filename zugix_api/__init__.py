from dotenv import load_dotenv
from flask import Flask

load_dotenv()

from zugix_api.config import config
from zugix_api.extensions import db, migrate


def create_app(config_name="development"):
    app = Flask(__name__)

    config_name = config_name or "development"

    if config_name not in config:
        raise ValueError(f"Unknown configuration: {config_name}")

    app.config.from_object(config[config_name])

    from zugix_api.models import User

    db.init_app(app)
    migrate.init_app(app, db)

    from zugix_api.main import main_bp
    from zugix_api.auth import auth_bp
    from zugix_api.admin import admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)

    return app