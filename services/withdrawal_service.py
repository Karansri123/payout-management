from datetime import datetime, timedelta
from models import db, User, Payout


def withdraw(user_id, amount):

    user = User.query.get(user_id)

    if not user:
        return {"error": "User not found"}, 404

    if user.withdrawable_balance < amount:
        return {"error": "Insufficient balance"}, 400

    if user.last_withdrawal:
        if datetime.utcnow() - user.last_withdrawal < timedelta(hours=24):
            return {
                "error": "Withdrawal allowed only once every 24 hours"
            }, 400

    user.withdrawable_balance -= amount
    user.last_withdrawal = datetime.utcnow()

    payout = Payout(
        user_id=user.id,
        amount=amount,
        payout_type="withdrawal",
        status="pending"
    )

    db.session.add(payout)
    db.session.commit()

    return {
        "message": "Withdrawal request created successfully"
    }, 200