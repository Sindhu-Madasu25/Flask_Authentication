from flask import Flask
from routes.register_routes import register_bp
from routes.login_routes import login_bp

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "App is running 🚀"

app.register_blueprint(register_bp)
app.register_blueprint(login_bp)

if __name__ == "__main__":
    app.run(debug=True)
