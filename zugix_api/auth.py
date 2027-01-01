import re
from datetime import datetime, timedelta, timezone
from functools import wraps

import jwt
from flask import Blueprint, current_app, g, jsonify, request
from sqlalchemy.exc import IntegrityError
from werkzeug.security import (
    check_password_hash,
    generate_password_hash
)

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


def require_auth(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        parts = request.headers.get(
            "Authorization", ""
        ).split()

        if len(parts) != 2 or parts[0].lower() != "bearer":
            return error_response(
                "unauthorized",
                "A valid access token is required.",
                401
            )

        secret = current_app.config["JWT_SECRET"]

        if (
            not isinstance(secret, str)
            or len(secret.encode("utf-8")) < 32
            or secret == "your-jwt-secret-here"
        ):
            return error_response(
                "configuration_error",
                "Authentication is temporarily unavailable.",
                500
            )

        try:
            payload = jwt.decode(
                parts[1],
                secret,
                algorithms=[
                    current_app.config["JWT_ALGORITHM"]
                ],
                options={
                    "require": ["sub", "exp"]
                }
            )

            subject = payload["sub"]

            if (
                not isinstance(subject, str)
                or not subject.isascii()
                or not subject.isdecimal()
                or len(subject) > 19
            ):
                raise ValueError("Invalid subject")

            user_id = int(subject)

            if not 1 <= user_id <= 2**63 - 1:
                raise ValueError("Invalid user ID")

        except jwt.ExpiredSignatureError:
            return error_response(
                "token_expired",
                "Access token has expired. Please log in again.",
                401
            )

        except (
            jwt.InvalidTokenError,
            ValueError,
            TypeError,
            OverflowError
        ):
            return error_response(
                "invalid_token",
                "Access token is invalid.",
                401
            )

        g.current_user_id = user_id

        return view(*args, **kwargs)

    return wrapped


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


@auth_bp.route("/login", methods=["POST"])
def login():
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
        or not password
        or len(password) > 128
    ):
        return error_response(
            "invalid_password",
            "A valid password is required."
        )

    user = find_user_by_email(email)

    if user is None or not check_password_hash(
        user.password_hash,
        password
    ):
        return error_response(
            "invalid_credentials",
            "Invalid email or password.",
            401
        )

    secret = current_app.config["JWT_SECRET"]

    if (
        not isinstance(secret, str)
        or len(secret.encode("utf-8")) < 32
        or secret == "your-jwt-secret-here"
    ):
        return error_response(
            "configuration_error",
            "Authentication is temporarily unavailable.",
            500
        )

    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=current_app.config["JWT_LIFETIME_MINUTES"]
    )

    payload = {
        "sub": str(user.id),
        "role": user.role,
        "exp": expires_at
    }

    token = jwt.encode(
        payload,
        secret,
        algorithm=current_app.config["JWT_ALGORITHM"]
    )

    response = jsonify({"token": token})
    response.headers["Cache-Control"] = "no-store"

    return response, 200


@auth_bp.route("/profile", methods=["GET"])
@require_auth
def profile():
    user = db.session.get(User, g.current_user_id)

    if user is None:
        return error_response(
            "unauthorized",
            "A valid access token is required.",
            401
        )

    response = jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    })

    response.headers["Cache-Control"] = "no-store"

    return response, 200


@auth_bp.route("/profile", methods=["PATCH"])
@require_auth
def update_profile():
    user = db.session.get(User, g.current_user_id)

    if user is None:
        return error_response(
            "unauthorized",
            "A valid access token is required.",
            401
        )

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error_response(
            "invalid_json",
            "Request body must be a JSON object."
        )

    if set(data) - {"email"}:
        return error_response(
            "invalid_fields",
            "Only the email field can be updated."
        )

    email = data.get("email")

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

    if email != user.email:
        existing_user = find_user_by_email(email)

        if (
            existing_user is not None
            and existing_user.id != user.id
        ):
            return error_response(
                "duplicate_email",
                "That email address is already registered."
            )

        user.email = email

        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()

            existing_user = find_user_by_email(email)

            if (
                existing_user is not None
                and existing_user.id != g.current_user_id
            ):
                return error_response(
                    "duplicate_email",
                    "That email address is already registered."
                )

            raise

    response = jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    })

    response.headers["Cache-Control"] = "no-store"

    return response, 200
