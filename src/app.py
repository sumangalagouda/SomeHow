from flask import Flask
from flask_cors import CORS
from auth.jwt import configure_jwt
from api.endpoints import api_blueprint

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config.from_object('config.Config')
    configure_jwt(app)
    app.register_blueprint(api_blueprint, url_prefix='/api')
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000)