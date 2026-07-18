from models import db, Sale, Payout, User

def process_advance_payout():

    pending_sales = Sale.query.filter_by(
        status="pending",
        advance_paid=False
    ).all()

    for sale in pending_sales:

        advance = sale.earning * 0.10

        sale.advance_paid = True
        sale.advance_amount = advance

        user = User.query.get(sale.user_id)
        user.withdrawable_balance += advance

        payout = Payout(
            user_id=user.id,
            sale_id=sale.id,
            amount=advance,
            payout_type="advance",
            status="success"
        )

        db.session.add(payout)

    db.session.commit()