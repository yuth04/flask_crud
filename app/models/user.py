from .. import db
from .shared import TimestampMixin

class User(TimestampMixin, db.Model):
    __tablename__ = "users"
    
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(100),  nullable = False)
    email = db.Column(db.String(120), unique = True, nullable = False)
        
    
    orders = db.relationship("Order",backref = "user", lazy = True)
    
    def to_dict(self, include_orders = False):
        data = {
            "id": self.id,
            "name":self.name,
            "email":self.email
        } 
        if include_orders:
            data["orders"] = [o.to_dict() for o in self.orders]
            
            return data