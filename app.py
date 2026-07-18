from flask import Flask
from config import Config
from models import db
from routes.users import users_bp
from routes.sales import sales_bp
from routes.payouts import payouts_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(users_bp)
app.register_blueprint(sales_bp)
app.register_blueprint(payouts_bp)


@app.route("/")
def home():
    return {
        "message": "User Payout Management System API is running!"
    }

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)