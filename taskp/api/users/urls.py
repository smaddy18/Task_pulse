from flask_restful import Api
from .resources import UserListResource

api = Api()

api.add_resource(UserListResource, "/")