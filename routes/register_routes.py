from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from models.register_model import insert_user
import mysql.connector

register_bp = Blueprint("register", __name__)

@register_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json(force=True)

        required_fields = [
            "first_name", "last_name", "dob", "email",
            "phone_number", "gender", "address",
            "password", "confirm_password"
        ]

        if not all(field in data for field in required_fields):
            return jsonify({"message": "All fields are required"}), 400

        if data["password"] != data["confirm_password"]:
            return jsonify({"message": "Passwords do not match"}), 400

        hashed_password = generate_password_hash(data["password"])

        success, message = insert_user(data, hashed_password)

        if not success:
            return jsonify({"message": message}), 500

        return jsonify({"message": message}), 201

    except mysql.connector.IntegrityError:
        return jsonify({"message": "Email already registered"}), 409

    except Exception as e:
        print("REGISTER ROUTE ERROR:", e)
        return jsonify({"error": str(e)}), 500
