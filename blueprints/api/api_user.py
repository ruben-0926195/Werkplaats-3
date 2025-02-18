from flask import Blueprint
from models.user_model import UserModel
from flask import request, abort


api_user = Blueprint("api_user", __name__)

@api_user.route("/", methods=["GET"])
def get_all_user():
    pass
        
@api_user.route("/<user_id>", methods=["GET"])
def get_user(user_id):
    pass

@api_user.route("/", methods=["POST"])
def create_user():
    data = request.get_json().get("data", {})

    user_data = {
        'email': data.get("email"),
        'wachtwoord': data.get("wachtwoord"),
        'voornaam': data.get("voornaam"),
        'tussenvoegsel': data.get("tussenvoegsel") or None,
        'achternaam': data.get("achternaam"),
        'geboortedatum': data.get("geboortedatum"),
        'geslacht': data.get("geslacht"),
        'postcode': data.get("postcode"),
        'telefoonnummer': data.get("telefoonnummer"),
        'introductie': data.get("introductie"),
        'beperkingen': data.get("beperkingen"),
        'hulpmiddelen': data.get("hulpmiddelen"),
        'contact_voorkeur': data.get("contact_voorkeur"),
        'onderzoektype_voorkeur': data.get("onderzoektype_voorkeur", None),
        'heeft_voogd': data.get("heeft_voogd"),
        'naam_voogd': data.get("naam_voogd") if data.get("heeft_voogd") else None,
        'email_voogd': data.get("email_voogd") if data.get("heeft_voogd") else None,
        'telefoonnummer_voogd': data.get("telefoonnummer_voogd") if data.get("heeft_voogd") else None,
        'status': 'Nieuw',
        'voorwaarden_akkoord': data.get("voorwaarden_akkoord")
    }

    if user_data['onderzoektype_voorkeur']:
        user_data['onderzoektype_voorkeur'] = ",".join(user_data['onderzoektype_voorkeur'])

    try:
        um = UserModel()
        resp = um.create_user(**user_data)

        if not resp:
            return abort(500, description="Registratie mislukt")

        return {
            "success": True,
            "message": "Registratie succesvol"
        }, 200
    except Exception as e:
        return abort(500, description=f"Registratie mislukt, ${e}")

@api_user.route("/<user_id>", methods=["PATCH"])
def update_user(user_id):
    pass

@api_user.route("/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    pass