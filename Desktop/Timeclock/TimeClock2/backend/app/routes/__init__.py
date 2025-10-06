from flask import Blueprint, jsonify

bp = Blueprint('api', __name__)

@bp.route("/api/ping")
def ping():
    return jsonify({"message": "Pong! TimeClock 2.0 is alive."})

def register_routes(app):
    app.register_blueprint(bp)
