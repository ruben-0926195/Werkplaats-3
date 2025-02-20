from flask import Blueprint
from models.user_model import UserModel
from flask import request, abort, url_for


api_user = Blueprint("api_user", __name__)

@api_user.route("/", methods=["GET"])
def get_all_user():
    pass
        
@api_user.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    pass

@api_user.route("/", methods=["POST"])
def create_user():
    data = request.get_json()
    beperkingen = data.get("beperkingen")
    try:
        um = UserModel()
        user_id = um.create_user(data)
        if user_id:
            resp = um.add_user_disabilities(user_id, beperkingen)
            if resp:
                return {
                    "success": True,
                    "message": "Registratie succesvol",
                    "redirect": url_for("authorization.login")
                }, 200
        abort(500, description="Registratie mislukt")
    except Exception as e:
        abort(500, description=f"Registratie mislukt, ${e}")

@api_user.route("/<user_id>", methods=["PUT"])
def update_user(user_id):
    pass

@api_user.route("/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    pass