from flask_restful import Api
from .resources import ProjectListResource, ProjectItemResource


# Instanciation de l'API
api = Api()

api.add_resource(ProjectListResource, "/")
api.add_resource(ProjectItemResource, "/<int:project_id>/")