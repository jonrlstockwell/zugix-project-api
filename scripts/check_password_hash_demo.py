from getpass import getpass

from werkzeug.security import check_password_hash

from zugix_api import create_app
from zugix_api.extensions import db
from zugix_api.models import User


def main():
    app = create_app("development")

    email = input("Test user email: ").strip().lower()

    with app.app_context():
        user = db.session.scalar(
            db.select(User).where(User.email == email)
        )

        if user is None:
            raise SystemExit("Test user not found.")

        correct_password = getpass("Enter the correct password: ")
        incorrect_password = getpass("Enter an incorrect password: ")

        correct_result = check_password_hash(
            user.password_hash,
            correct_password
        )

        incorrect_result = check_password_hash(
            user.password_hash,
            incorrect_password
        )

        print("Correct password:", correct_result)
        print("Incorrect password:", incorrect_result)


if __name__ == "__main__":
    main()