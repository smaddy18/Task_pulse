from flask_restful import Api
from .resources import UserListResource, UserItemResource

api = Api()

api.add_resource(UserListResource, "/")
api.add_resource(UserItemResource, "/<int:user_id>/")