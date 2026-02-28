from flask import Flask
from Application.models import User
from Application.database import db
from Application.security import jwt
from Application.config import LocalDevelopmentConfig
 
app = None

def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    jwt.init_app(app)
    app.app_context().push()
    return app

app = create_app()

from Application.routes import *

if __name__ == "__main__":
    # db.create_all()
    # user = User(username = "batman", email = "batman@gmail.com", password = "batman123", role = "admin")
    # db.session.add(user)
    # db.session.commit()
    # print("dataBaseCreated")

    app.run()