from flask import Flask
from flask_cors import CORS
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    # Configurar rotas
    from .routes.api_routes import configurar_rotas
    from flask_restful import Api

    api = Api(app)
    configurar_rotas(api)

    return app


app = create_app()
