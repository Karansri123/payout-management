from models import db, User, Payout


def recover_failed_payout(payout_id):

    payout = Payout.query.get(payout_id)

    if not payout:
        return {"error": "Payout not found"}, 404

    if payout.status == "failed":

        return {"error": "Already recovered"}, 400

    user = User.query.get(payout.user_id)

    user.withdrawable_balance += payout.amount

    payout.status = "failed"

    db.session.commit()

    return {
        "message": "Recovery completed successfully"
    }, 200