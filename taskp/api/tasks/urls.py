from flask_restful import Api
from .resources import TaskListResource, TaskItemResource

api = Api()

api.add_resource(TaskListResource, "/")
api.add_resource(TaskItemResource, "/<int:task_id>/")