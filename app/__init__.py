from flask import Flask
from config import Config

def create_app():
    # `public/static` works both for Flask/Gunicorn hosts and Vercel's CDN.
    app = Flask(__name__, static_folder='../public/static', template_folder='main/templates')
    app.config.from_object(Config)

    from .main import main as main_blueprint
    app.register_blueprint(main_blueprint)

    return app
