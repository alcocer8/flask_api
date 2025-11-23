from flask_restful import Resource
from flask import request
from marshmallow import ValidationError
from sqlalchemy import select

from app.database import session
from app.models import User
from app.schemas import UserInputSchema, UserSchema

user_input_schema = UserInputSchema()
user_schema = UserSchema()

class UserResource(Resource):

    def get(self, user_id):
        # Validamos que tengamos 
        data = session.get(User, user_id)
        return user_schema.dump(data)
        

    def post(self):
        try:
            data = user_input_schema.load(request.get_json())
            new_user = User(name=data.get("name"), email=data.get("email"))
            session.add(new_user)
            session.commit()
        except ValidationError as err:
            return err.messages, 500
        except Exception as err:
            return {"message" : "Tuvimos un error."}, 500

        return {"message": "Usuario Creado"}

# class UsersResource(Resource):
#     def get(self):
#         pass