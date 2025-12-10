from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Product, Order

products_bp = Blueprint("products", __name__)

def error_response(message, status=400):
    return jsonify({"error": message}), status

@products_bp.route("", methods=["GET", "POST"])
def products_collection():
    if request.method == "GET":
        products = Product.query.all()
        return jsonify([p.to_dict() for p in products])

    data = request.get_json() or {}
    name = data.get("name")
    price = data.get("price", 0.0)
    stock = data.get("stock", 0)

    if not name:
        return error_response("name is required")

    if Product.query.filter_by(name=name).first():
        return error_response("product name already exists", 409)

    product = Product(name=name, price=price, stock=stock)
    try:
        db.session.add(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error creating product: {e}", 500)

    return jsonify(product.to_dict()), 201

@products_bp.route("/<int:product_id>", methods=["GET", "PUT", "DELETE"])
def product_item(product_id):
    product = Product.query.get_or_404(product_id)

    if request.method == "GET":
        return jsonify(product.to_dict(include_orders=True))

    if request.method == "PUT":
        data = request.get_json() or {}
        if "name" in data:
            other = Product.query.filter_by(name=data["name"]).first()
            if other and other.id != product.id:
                return error_response("product name already exists", 409)
            product.name = data["name"]
        if "price" in data:
            product.price = float(data["price"])
        if "stock" in data:
            product.stock = int(data["stock"])

        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            return error_response(f"DB error updating product: {e}", 500)

        return jsonify(product.to_dict(include_orders=True))

    try:
        db.session.delete(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error deleting product: {e}", 500)

    return "", 204
