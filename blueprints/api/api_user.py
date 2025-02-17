from flask import Blueprint
from models.user_model import UserModel


api_user = Blueprint("api_user", __name__)

@api_user.route("/", methods=["GET"])
def get_all_user():
    pass
        
@api_user.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    pass

@api_user.route("/", methods=["POST"])
def add_user():
    pass

@api_user.route("/<user_id>", methods=["PATCH"])
def update_user(user_id):
    pass

@api_user.route("/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    pass