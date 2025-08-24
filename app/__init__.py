from flask import Flask
from app.routes import bp
from app.models import init_db

def create_app():
    app = Flask(__name__)
    init_db()
    app.register_blueprint(bp)
    return app
