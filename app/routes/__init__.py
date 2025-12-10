# from .user import User
# from .product import Product
# from .order import Order
# from .shared import TimestampMixin

# __all__ = [
#     "User",
#     "Product",
#     "Order",
#     "TimestampMixin"
# ]
from .users import users_bp
from .products import products_bp
from .orders import orders_bp

__all__ = ["users_bp", "products_bp", "orders_bp"]
