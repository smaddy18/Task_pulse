from flask_restful import Api
from .resources import ProjectListResource, ProjectItemResource, ProjectMemberListResource


# Instanciation de l'API
api = Api()

api.add_resource(ProjectListResource, "/")
api.add_resource(ProjectItemResource, "/<int:project_id>/")
api.add_resource(ProjectMemberListResource, "/<int:project_id>/members/")