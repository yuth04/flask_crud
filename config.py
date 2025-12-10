import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(basedir, "intelli_app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS  = False
    # SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")
    # SQLALCHEMY_DATABASE_URI = (
    #     os.environ.get("DATABASE_URL")
    #     or "sqlite:///" + os.path.join(BASE_DIR, "instance\\users.db")
        
    # )
    # SQLALCHEMY_TRACK_MODIFICATIONS = False