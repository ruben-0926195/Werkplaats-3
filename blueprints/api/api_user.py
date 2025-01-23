from flask import Blueprint, jsonify


api_user = Blueprint("api_user", __name__)

@api_user.route("/get-user-details/<user_id>")
def get_user_details(user_id):
    user = {
        "user_id": user_id,
        "name": "John Doe",
        "email": "john.doe@example.com",
        "age": 30,
        "address": "123 Main Street, Springfield, IL",
        "is_active": True
    }
    return jsonify(user), 200