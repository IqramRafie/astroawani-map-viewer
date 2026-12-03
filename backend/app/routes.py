from flask import Blueprint, abort, current_app, jsonify, request
from .services.feedparser import fetch_items

bp = Blueprint("api", __name__, url_prefix="/api")

@bp.route("/categories")
def categories():
    return jsonify(list(current_app.config["RSS_URLS"]))

@bp.route("/items")
def items():
    feeds = current_app.config["RSS_URLS"]
    category = request.args.get("category") or next(iter(feeds), None)
    if category not in feeds:
        abort(404, description="Unknown category: {category}")

    cache = current_app.extensions["feed_cache"]
    return jsonify(cache.get(category, lambda: fetch_items(feeds[category])))

