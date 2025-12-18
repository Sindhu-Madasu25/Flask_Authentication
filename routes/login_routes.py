from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash
from models.login_model import get_user_by_username

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json(force=True)

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return jsonify({"message": "Username and password required"}), 400

        user = get_user_by_username(username)

        if user and check_password_hash(user["password"], password):
            return jsonify({"message": "Login successful"}), 200

        return jsonify({"message": "Invalid username or password"}), 401

    except Exception as e:
        print("LOGIN ROUTE ERROR:", e)
        return jsonify({"error": str(e)}), 500
