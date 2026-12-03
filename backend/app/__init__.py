from flask import Flask
from .config import Config
from .routes import bp
from .services.cache import TTLCache

def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)
    app.register_blueprint(bp)
    app.extensions["feed_cache"] = TTLCache(app.config["CACHE_TTL"])
    return app