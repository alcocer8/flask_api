from flask import Flask
from flask_restful import Api, Resource
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, DeclarativeBase

from app.database import Base
from app.routes import user_bp
from app.models import User


def init_app():
    app = Flask(__name__)

    # Creando los modelos de BD
    engine = create_engine("sqlite:///database.db", echo=True)
    Base.metadata.create_all(engine)

    # Registrando las rutas
    app.register_blueprint(user_bp)

    return app

