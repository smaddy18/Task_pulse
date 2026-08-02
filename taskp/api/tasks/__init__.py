from flask import Blueprint
from .urls import api

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/v1/tasks")

api.init_app(tasks_bp)