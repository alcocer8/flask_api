from flask_restful import Resource
from flask import request

from app.database import session
from app.models import User


class UserResource(Resource):
    def get(self):
        return {"message": "Obteniendo informacion desde resource"}

    def post(self):
        data = request.get_json()

        
        new_user =User(name=data.get("name"), email=data.get("email"))
        session.add(new_user)
        session.commit()

        return {"message": "Usuario Creado"}
