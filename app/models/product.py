from .. import db
from .shared import TimestampMixin

class Product(TimestampMixin, db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(150), unique = True, nullable = False)
    price = db.Column(db.Float, nullable = False, default =0.0)
    stock = db.Column(db.Integer, nullable = False, default =0)