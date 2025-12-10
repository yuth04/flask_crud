from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Product, Order

users_bp = Blueprint("users", __name__)

def error_response(message, status=400):
    return jsonify({"error": message}), status

@users_bp.route("", methods=["GET", "POST"])
def users_collection():
    if request.method == "GET":
        users = User.query.all()
        return jsonify([u.to_dict() for u in users])

    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return error_response("name and email are required")

    if User.query.filter_by(email=email).first():
        return error_response("email already exists", 409)

    user = User(name=name, email=email)
    try:
        db.session.add(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error creating user: {e}", 500)

    return jsonify(user.to_dict()), 201
@users_bp.route("/<int:user_id>", methods=["GET", "PUT", "DELETE"])
def user_item(user_id):
    user = User.query.get_or_404(user_id)

    if request.method == "GET":
        return jsonify(user.to_dict(include_orders=True))

    if request.method == "PUT":
        data = request.get_json() or {}
        if "name" in data:
            user.name = data["name"]
        if "email" in data:
            other = User.query.filter_by(email=data["email"]).first()
            if other and other.id != user.id:
                return error_response("email already used by another user", 409)
            user.email = data["email"]

        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            return error_response(f"DB error updating user: {e}", 500)

        return jsonify(user.to_dict(include_orders=True))

    # DELETE
    try:
        db.session.delete(user)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error deleting user: {e}", 500)

    return "", 204
