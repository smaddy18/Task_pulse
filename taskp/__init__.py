import os
from flask import Flask
from config import config_by_name


def create_app(config_name=None):
    if not config_name:
        # Récupère "development" ou "production", etc. depuis le .env (par défaut "development")
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)

    # Chargement de la classe de configuration appropriée
    app.config.from_object(config_by_name[config_name])

    # Initialisation des extensions
    from .models import db
    db.init_app(app)

    @app.route("/")
    def index():
        return f"App running in {config_name} mode !"

    return app