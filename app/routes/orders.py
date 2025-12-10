from flask import Blueprint, request, jsonify
from app import db
from app.models import User, Order, Product

orders_bp = Blueprint("orders", __name__)  # consistent name

def error_response(message, status=400):
    return jsonify({"error": message}), status

@orders_bp.route("", methods=["GET", "POST"])
def order_collection():
    if request.method == "GET":
        orders = Order.query.all()  # fixed typo Orderl -> Order
        return jsonify([
            o.to_dict(include_user=True, include_products=True) for o in orders
        ])

    data = request.get_json() or {}
    user_id = data.get("user_id")
    product_ids = data.get("product_ids", [])
    status = data.get("status", "pending")  # removed extra space

    if not user_id:
        return error_response("user_id is required")
    if not isinstance(product_ids, list) or not product_ids:
        return error_response("product_ids must be a non-empty list of IDs")

    user = User.query.get(user_id)
    if not user:
        return error_response("User not found", 400)

    products = Product.query.filter(Product.id.in_(product_ids)).all()
    if len(products) != len(set(product_ids)):
        return error_response("One or more product_ids are invalid", 400)

    order = Order(user_id=user_id, status=status, products=products)
    try:
        db.session.add(order)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error creating order: {e}", 500)

    return jsonify(order.to_dict(include_user=True, include_products=True)), 200


@orders_bp.route("/<int:order_id>", methods=["GET", "PUT", "DELETE"])
def order_item(order_id):
    order = Order.query.get_or_404(order_id)

    if request.method == "GET":
        return jsonify(order.to_dict(include_user=True, include_products=True))

    if request.method == "PUT":
        data = request.get_json() or {}
        if "status" in data:
            order.status = data["status"]

        if "product_ids" in data:
            product_ids = data["product_ids"]
            if not isinstance(product_ids, list):
                return error_response("product_ids must be a list of IDs")
            products = Product.query.filter(Product.id.in_(product_ids)).all()
            if len(products) != len(set(product_ids)):
                return error_response("one or more product_ids are invalid", 400)
            order.products = products

        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            return error_response(f"DB error updating order: {e}", 500)

        return jsonify(order.to_dict(include_user=True, include_products=True))

    # DELETE
    try:
        db.session.delete(order)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return error_response(f"DB error deleting order: {e}", 500)

    return "", 204
