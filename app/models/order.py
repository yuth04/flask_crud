from .. import db
from .shared import TimestampMixin

order_items = db.Table(
    "order_items",
    db.Column("order_id", db.Integer, db.ForeignKey("orders.id"), primary_key = True),
    db.Column("product_id", db.Integer, db.ForeignKey("products.id"), primary_key = True)
)

class Order(TimestampMixin, db.Model):
    __tablename__ = "orders"
    id = db.Column(db.Integer, primary_key = True)
    status = db.Column(db.String(50), nullable = False, default = "pending")
    
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

     
    products = db.relationship(
        "Product",
        secondary = order_items,
        lazy = "subquery",
        backref = db.backref("orders", lazy = True)
    )