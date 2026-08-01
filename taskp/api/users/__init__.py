from flask import Blueprint
from .urls import api

users_bp = Blueprint("users", __name__, url_prefix="/api/v1/users")

api.init_app(users_bp)