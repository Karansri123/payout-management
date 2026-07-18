from models import db, Sale, User, Payout


def reconcile_sale(sale_id, status):
    sale = Sale.query.get(sale_id)

    if not sale:
        return {"error": "Sale not found"}, 404

    if sale.status != "pending":
        return {"error": "Sale already reconciled"}, 400

    user = User.query.get(sale.user_id)

    if status == "approved":

        remaining_amount = sale.earning - sale.advance_amount

        user.withdrawable_balance += remaining_amount

        payout = Payout(
            user_id=user.id,
            sale_id=sale.id,
            amount=remaining_amount,
            payout_type="final",
            status="success"
        )

        db.session.add(payout)

    elif status == "rejected":

        user.withdrawable_balance -= sale.advance_amount

        payout = Payout(
            user_id=user.id,
            sale_id=sale.id,
            amount=-sale.advance_amount,
            payout_type="adjustment",
            status="success"
        )

        db.session.add(payout)

    else:
        return {"error": "Invalid status"}, 400

    sale.status = status

    db.session.commit()

    return {
        "message": f"Sale {status} successfully"
    }, 200