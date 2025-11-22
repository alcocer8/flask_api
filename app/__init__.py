from flask import Flask
from app.routes import user_bp
from app.database import Base, engine 

def init_app():
    app = Flask(__name__)

    # Creado las tablas si es necesario
    Base.metadata.create_all(engine)

    # Registrando las rutas
    app.register_blueprint(user_bp)

    return app

