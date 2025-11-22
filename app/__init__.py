from flask import Flask
from flask_restful import Api, Resource
from app.routes import user_bp


def init_app():
    app = Flask(__name__)
    app.register_blueprint(user_bp)

    return app

