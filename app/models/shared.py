# from .. import db
# from datetime import datetime
# class TimestampMixin:
#     created_at = db.Column(db.Datetime, default = datetime.utcnow)
#     updated_at = db.Column(
#         db.Datetime, default = datetime.utcnow, onupdate=datetime.utcnow
#     )
from datetime import datetime
from app import db   # or from .. import db depending on your structure

class TimestampMixin:
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
