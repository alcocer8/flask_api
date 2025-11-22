from flask import Blueprint
from flask_restful import Api, Resource

# Cramos el blueprint
user_bp = Blueprint("users", __name__)

api = Api(user_bp)

class Users(Resource):
    def get(self):
        return {"message" : "Se obtienen usuarios"}

api.add_resource(Users, "/users")