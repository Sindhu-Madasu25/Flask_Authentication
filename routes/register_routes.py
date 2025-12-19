from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from models.register_model import Registration
from models.login_model import Login
from config import db

register_bp = Blueprint("register", __name__)

@register_bp.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json()

        required = [
            "first_name", "last_name", "dob", "email",
            "phone_number", "gender", "address",
            "password", "confirm_password"
        ]

        if not all(data.get(k) for k in required):
            return jsonify({"message": "All fields required"}), 400

        if data["password"] != data["confirm_password"]:
            return jsonify({"message": "Passwords do not match"}), 400

        # Check existing user
        if Login.query.filter_by(username=data["email"]).first():
            return jsonify({"message": "Email already registered"}), 409

        new_user = Registration(
            first_name=data["first_name"],
            last_name=data["last_name"],
            dob=data["dob"],
            email=data["email"],
            phone_number=data["phone_number"],
            gender=data["gender"],
            address=data["address"]
        )

        login_user = Login(
            username=data["email"],
            password=generate_password_hash(data["password"])
        )

        db.session.add(new_user)
        db.session.add(login_user)
        db.session.commit()

        return jsonify({"message": "Registration successful"}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@register_bp.route("/users/<email>", methods=["GET"])
def get_user_by_email(email):
    try:
        user = Registration.query.filter_by(email=email).first()

        if not user:
            return jsonify({"message": "User not found"}), 404

        return jsonify({
            "id": user.id,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "dob": str(user.dob),
            "email": user.email,
            "phone_number": user.phone_number,
            "gender": user.gender,
            "address": user.address
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
