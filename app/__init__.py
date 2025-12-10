from flask import Flask, render_template, redirect, request, url_for
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    # Import models
    from .models.user import User
    from .models.product import Product
    from .models.order import Order

    # Register API blueprints
    from .routes.users import users_bp
    from .routes.products import products_bp
    from .routes.orders import orders_bp

    app.register_blueprint(users_bp, url_prefix="/api/users")
    app.register_blueprint(products_bp, url_prefix="/api/products")
    app.register_blueprint(orders_bp, url_prefix="/api/orders")

    # ------------------------
    # HTML PAGE ROUTES
    # ------------------------

    @app.route("/", methods=["GET"])
    def index():
        return render_template("index.html")

    # USERS PAGE
    @app.route("/users", methods=["GET", "POST"])
    def users_page():
        error = None

        if request.method == "POST":
            name = request.form.get("name")
            email = request.form.get("email")

            if not name or not email:
                error = "Name and Email are required."
            elif User.query.filter_by(email=email).first():
                error = "Email already exists."
            else:
                try:
                    user = User(name=name, email=email)
                    db.session.add(user)
                    db.session.commit()
                    return redirect(url_for("users_page"))
                except Exception as e:
                    db.session.rollback()
                    error = f"DB Error: {e}"

        users = User.query.order_by(User.id).all()
        return render_template("User.html", users=users, error=error)

    #  PRODUCTS PAGE 
    @app.route("/products", methods=["GET", "POST"])
    def products_page():
        error = None

        if request.method == "POST":
            name = request.form.get("name")
            price = request.form.get("price", "0")
            stock = request.form.get("stock", "0")

            if not name:
                error = "Product name is required."
            elif Product.query.filter_by(name=name).first():
                error = "Product already exists."
            else:
                try:
                    product = Product(
                        name=name,
                        price=float(price),
                        stock=int(stock)
                    )
                    db.session.add(product)
                    db.session.commit()
                    return redirect(url_for("products_page"))
                except Exception as e:
                    db.session.rollback()
                    error = f"DB Error: {e}"

        products = Product.query.order_by(Product.id).all()
        return render_template("products.html", products=products, error=error)

    # ORDERS PAGE
    @app.route("/orders", methods=["GET", "POST"])
    def orders_page():
        error = None
        users = User.query.order_by(User.id).all()
        products = Product.query.order_by(Product.id).all()

        if request.method == "POST":
            user_id = request.form.get("user_id")
            product_ids = request.form.getlist("product_ids")
            status = request.form.get("status", "pending")

            if not user_id:
                error = "User is required."
            elif not product_ids:
                error = "Select at least one product."
            else:
                try:
                    user = User.query.get(int(user_id))
                    if not user:
                        error = "User not found."
                    else:
                        pid_ints = [int(i) for i in product_ids]
                        prods = Product.query.filter(Product.id.in_(pid_ints)).all()

                        if len(prods) != len(pid_ints):
                            error = "Invalid product selection."
                        else:
                            order = Order(user_id=user_id, status=status, products=prods)
                            db.session.add(order)
                            db.session.commit()
                            return redirect(url_for("orders_page"))

                except Exception as e:
                    db.session.rollback()
                    error = f"DB Error: {e}"

        orders = Order.query.order_by(Order.id).all()
        return render_template(
            "orders.html",
            users=users,
            products=products,
            orders=orders,
            error=error
        )

    # ------------------------
    # CREATE TABLES
    # ------------------------
    with app.app_context():
        db.create_all()

    return app
