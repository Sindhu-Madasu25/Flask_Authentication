from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash
from models.login_model import Login

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return jsonify({"message": "Username and password required"}), 400

        user = Login.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            return jsonify({"message": "Login successful"}), 200

        return jsonify({"message": "Invalid username or password"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@login_bp.route("/login/<username>", methods=["GET"])
def get_login_by_username(username):
    try:
        user = Login.query.filter_by(username=username).first()

        if not user:
            return jsonify({"message": "User not found"}), 404

        return jsonify({
            "login_id": user.login_id,
            "username": user.username
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
