from flask import Blueprint, g, jsonify

from zugix_api.auth import error_response, require_auth
from zugix_api.extensions import db
from zugix_api.models import User


admin_bp = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin_bp.route("/ping", methods=["GET"])
@require_auth
def ping():
    user = db.session.get(User, g.current_user_id)

    if user is None:
        return error_response(
            "unauthorized",
            "A valid access token is required.",
            401
        )

    if user.role != "admin":
        return error_response(
            "forbidden",
            "Administrator access is required.",
            403
        )

    response = jsonify({
        "status": "ok",
        "role": user.role
    })

    response.headers["Cache-Control"] = "no-store"

    return response, 200
