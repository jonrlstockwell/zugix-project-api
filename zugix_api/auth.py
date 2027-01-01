import re

from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash

from zugix_api.extensions import db
from zugix_api.models import User


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def error_response(code, message, status=400):
    return jsonify({
        "error": {
            "code": code,
            "message": message
        }
    }), status


def find_user_by_email(email):
    return db.session.scalar(
        db.select(User).where(User.email == email)
    )


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_response(
            "invalid_json",
            "Request body must be a JSON object."
        )

    email = data.get("email")
    password = data.get("password")

    if not isinstance(email, str):
        return error_response(
            "invalid_email",
            "A valid email address is required."
        )

    email = email.strip().lower()

    if len(email) > 254 or not EMAIL_PATTERN.fullmatch(email):
        return error_response(
            "invalid_email",
            "A valid email address is required."
        )

    if (
        not isinstance(password, str)
        or not 8 <= len(password) <= 128
        or not password.strip()
    ):
        return error_response(
            "invalid_password",
            "A valid password is required."
        )

    if find_user_by_email(email) is not None:
        return error_response(
            "duplicate_email",
            "That email address is already registered."
        )

    user = User(
        email=email,
        password_hash=generate_password_hash(password)
    )

    db.session.add(user)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()

        if find_user_by_email(email) is not None:
            return error_response(
                "duplicate_email",
                "That email address is already registered."
            )

        raise

    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    }), 201