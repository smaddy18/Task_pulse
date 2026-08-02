import os
from flask import Flask
from config import config_by_name
from taskp.extensions import db, ma, migrate, swagger, jwt


def create_app(config_name=None):
    if not config_name:
        # Récupère "development" ou "production", etc. depuis le .env (par défaut "development")
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)

    # Chargement de la classe de configuration appropriée
    app.config.from_object(config_by_name[config_name])

    # import taskp.models

    # Initialisation de TOUTES les extensions sur l'application
    db.init_app(app)
    ma.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    

    # Enregistrement des Blueprints
    from taskp.api.projects import projects_bp
    app.register_blueprint(projects_bp)

    from taskp.api.users import users_bp
    app.register_blueprint(users_bp)

    from taskp.api.tasks import tasks_bp
    app.register_blueprint(tasks_bp)


    # Enregistrement de swagger
    swagger.init_app(app)


    @app.route("/")
    def index():
        return f"App running in {config_name} mode !"

    return app