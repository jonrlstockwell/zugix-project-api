import os


class Config:
    DEBUG = False
    TESTING = False

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_ALGORITHM = "HS256"
    JWT_SECRET = os.getenv("JWT_SECRET")

    JWT_LIFETIME_MINUTES = int(
        os.getenv("JWT_LIFETIME_MINUTES", "30")
    )

    if JWT_LIFETIME_MINUTES <= 0:
        raise ValueError(
            "JWT_LIFETIME_MINUTES must be a positive integer."
        )

    DATABASE_URL = os.getenv("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


class DevelopmentConfig(Config):
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = (
        Config.DATABASE_URL or "sqlite:///dev.db"
    )


class TestingConfig(Config):
    TESTING = True


class ProductionConfig(Config):
    DEBUG = False
    TESTING = False


config = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
