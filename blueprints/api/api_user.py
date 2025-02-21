from flask import Blueprint, abort, request, jsonify
from werkzeug.exceptions import HTTPException
from models.user_model import UserModel
from flask_jwt_extended import get_jwt, get_jwt_identity


api_user = Blueprint("api_user", __name__)

@api_user.route("/", methods=["GET"])
def get_all_user():
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    search_term = request.args.get("zoekterm")
    um = UserModel()



    try:
        result = um.get_all_user(user_email=user_email, role=role, search_term=search_term)


        if result is None or len(result) == 0:
            abort(404, description="Gebruikers niet gevonden")

        return jsonify({
            "success": True,
            "data": result,
            "message": "Gebruikers gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)


@api_user.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    payload = get_jwt()
    role = payload.get("role")
    um = UserModel()

    try:
        result = um.get_user(user_id=user_id, role=role)
        if result is None:
            abort(404, description="Gebruiker niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Gebruiker gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)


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