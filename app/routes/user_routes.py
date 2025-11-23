from flask import Blueprint
from flask_restful import Api
from app.resources.user_resource import UserResource, UsersResource

# Cramos el blueprint
user_bp = Blueprint("users", __name__)


api = Api(user_bp)
api.add_resource(UserResource, "/users/<int:user_id>")
api.add_resource(UsersResource, "/users")
