from flask import Blueprint
from .urls import api


# Déclaration du Blueprint
projects_bp = Blueprint("projects", __name__, url_prefix="/api/v1/projects")

# Initialisation de l'API sur le Blueprint
api.init_app(projects_bp)