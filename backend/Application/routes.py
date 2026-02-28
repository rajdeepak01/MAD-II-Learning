from flask import current_app as app, jsonify, request, abort
from .models import User
from flask_jwt_extended import create_access_token, current_user, jwt_required


def role_required(required_role):
    def wrapper(fn):
        @jwt_required()
        def decorator(*args, **kwargs):
            if current_user.role != required_role:
                return jsonify("unauthorized"),403
            return fn(*args, **kwargs)
        return decorator
    return wrapper

@app.route("/login", methods = ["POST"])
def login():
    username = request.json.get("username")
    password = request.json.get("password")

    user = User.query.filter_by(username = username).one_or_none()
    if not user:
        return jsonify(message = "Wrong Username or password"), 401
    
    access_token = create_access_token(identity = user)
    return jsonify(access_token=access_token)

@app.route("/who_am_i", methods = ["GET"])
@jwt_required("admin")
def protected():
    return jsonify(
        id = current_user.id,
        email = current_user.email,
        username = current_user.username,
        password = current_user.password,
        role = current_user.role
    )

@app.route("/adminonly")
@role_required("admin")
def admin_endpoint():
    return "Hello I am....."
