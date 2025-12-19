from flask import Flask
from config import init_db, db
from routes.register_routes import register_bp
from routes.login_routes import login_bp

app = Flask(__name__)

init_db(app)

app.register_blueprint(register_bp)
app.register_blueprint(login_bp)

@app.route("/")
def home():
    return "App running 🚀"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
