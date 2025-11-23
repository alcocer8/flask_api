from flask_restful import Resource
from flask import request
from marshmallow import ValidationError

from app.database import session
from app.models import User
from app.schemas import UserInputSchema, UserSchema
from app.utils import make_response

user_input_schema = UserInputSchema()


class UserResource(Resource):
    def get(self, user_id):
        # Validamos que tengamos el ususario
        data = session.get(User, user_id)

        if (not data):
            return make_response(404, "error", "Usuario no existe", {}, True)
        data = UserSchema(many=isinstance(data, list)).dump(data)

        return make_response(200, "success", "Usuario encontrado.", data)

    def patch(self, user_id):
        print("Actualizando")
        pass

    def delete(self, user_id):
        if not user_id:
            return make_response(422, "error", "Se requiere un id de usuario", {
                "user_id": "Es user_id es requerido"}, True)

        # Buscamos el registro
        try:
            user = session.get(User, user_id)
            if (not user):
                return make_response(
                    404, "failed", "No se encontro registro alguno", error=True)

            session.delete(user)
            session.commit()
        except Exception as e:
            print(e)
            return make_response(500, "error", "Error al eliminar el usuario", error=True)

        return make_response(200, "success", "Usuario Eliminado")


class UsersResource(Resource):
    def get(self):
        data = session.query(User).all()
        data = UserSchema(many=isinstance(data, list)).dump(data)
        return make_response(200, "success", "Lista de usuarios", data)

    def post(self):
        try:
            data = user_input_schema.load(request.get_json())
            new_user = User(name=data.get("name"), email=data.get("email"))
            session.add(new_user)
            session.commit()
        except ValidationError as err:
            return err.messages, 500
        except Exception as err:
            return {"message": "Tuvimos un error."}, 500

        return {"message": "Usuario Creado"}
