from flask import Blueprint, request, jsonify
from models import db, Sale, User
from services.reconciliation_service import reconcile_sale

sales_bp = Blueprint("sales", __name__)


@sales_bp.route("/sales", methods=["POST"])
def create_sale():

    data = request.get_json()

    user = User.query.get(data["user_id"])

    if not user:
        return jsonify({"error": "User not found"}), 404

    sale = Sale(
        user_id=data["user_id"],
        brand=data["brand"],
        earning=data["earning"],
        status="pending"
    )

    db.session.add(sale)
    db.session.commit()

    return jsonify({
        "message": "Sale created successfully",
        "sale_id": sale.id
    }), 201


@sales_bp.route("/sales/<int:sale_id>/reconcile", methods=["PUT"])
def reconcile(sale_id):

    data = request.get_json()

    response, status_code = reconcile_sale(
        sale_id,
        data["status"]
    )

    return jsonify(response), status_code