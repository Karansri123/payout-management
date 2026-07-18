from flask import Blueprint, request, jsonify
from services.advance_service import process_advance_payout
from services.withdrawal_service import withdraw
from services.recovery_service import recover_failed_payout

payouts_bp = Blueprint("payouts", __name__)


# Advance Payout
@payouts_bp.route("/advance-payout", methods=["POST"])
def advance():

    process_advance_payout()

    return jsonify({
        "message": "Advance payout processed successfully"
    })


# Withdraw
@payouts_bp.route("/withdraw", methods=["POST"])
def withdraw_money():

    data = request.get_json()

    response, status_code = withdraw(
        data["user_id"],
        data["amount"]
    )

    return jsonify(response), status_code


# Recover Failed Payout
@payouts_bp.route("/recover/<int:payout_id>", methods=["POST"])
def recover(payout_id):

    response, status_code = recover_failed_payout(payout_id)

    return jsonify(response), status_code