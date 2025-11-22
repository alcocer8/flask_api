from flask_restful import Resource


class UserResource(Resource):
    def get(self):
        return {"message" : "Obteniendo informacion desde resource"}