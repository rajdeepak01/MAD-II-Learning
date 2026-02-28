class Config():
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class LocalDevelopmentConfig(Config):
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///ecardDb.sqlite3"
    JWT_SECRET_KEY = "FINALONEXDDPP092939393XOP"
