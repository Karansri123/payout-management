from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    withdrawable_balance = db.Column(db.Float, default=0)

    last_withdrawal = db.Column(db.DateTime)

    sales = db.relationship("Sale", backref="user", lazy=True)

    payouts = db.relationship("Payout", backref="user", lazy=True)


class Sale(db.Model):
    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer,
                        db.ForeignKey("users.id"),
                        nullable=False)

    brand = db.Column(db.String(100), nullable=False)

    earning = db.Column(db.Float, nullable=False)

    status = db.Column(db.String(20), default="pending")

    advance_paid = db.Column(db.Boolean, default=False)

    advance_amount = db.Column(db.Float, default=0)

    created_at = db.Column(db.DateTime,
                           default=datetime.utcnow)


class Payout(db.Model):
    __tablename__ = "payouts"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer,
                        db.ForeignKey("users.id"),
                        nullable=False)

    sale_id = db.Column(db.Integer,
                        db.ForeignKey("sales.id"),
                        nullable=True)

    amount = db.Column(db.Float,
                       nullable=False)

    payout_type = db.Column(db.String(20))

    status = db.Column(db.String(20),
                       default="pending")

    created_at = db.Column(db.DateTime,
                           default=datetime.utcnow)