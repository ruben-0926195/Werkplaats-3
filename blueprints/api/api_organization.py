from flask import Blueprint, request, jsonify, abort
from models.organization_model import OrganizationModel
from werkzeug.exceptions import HTTPException
from flask_jwt_extended import get_jwt, get_jwt_identity


api_organization = Blueprint("api_organization", __name__)


@api_organization.route("/", methods=["GET"])
def get_organizations():
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        result = om.get_organizations(role=role)
        if result is None:
            abort(404, description="Organisaties niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Organisaties gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["GET"])
def get_organization(organization_id):
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        result = om.get_organization(organization_id=organization_id, role=role)
        if result is None:
            abort(404, description="Organisatie niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Organisatie gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/", methods=["POST"])
def create_organization():
    data = request.get_json()
    
    try:
        om = OrganizationModel()
        last_row_id = om.create_organization(data)
        if last_row_id:
            return {
                "success": True,
                "data": last_row_id,
                "message": "Organisatie succesvol registreerd"
            }, 201
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)


@api_organization.route("/<organization_id>", methods=["PATCH"])
def update_organization(organization_id):
    payload = get_jwt()
    organization_id_requester = get_jwt_identity()
    role = payload.get("role")
    data = request.get_json()
    
    if role != "organisatie":
        abort(401, description="U kunt geen organisaties verwijderen")
        
    if organization_id != organization_id_requester:
        abort(401, description="U kunt geen andere organisaties verwijderen :)")
        
    try:
        om = OrganizationModel()
        rowcount = om.update_organization(organization_id, data)
        if rowcount:
            return {
            "success": True,
            "message": "Wijzigingen voor uw organisatie zijn opgeslagen"
            }, 200
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["DELETE"])
def delete_organization(organization_id):
    payload = get_jwt()
    organization_id_requester = get_jwt_identity()
    role = payload.get("role")
    
    if role != "organisatie":
        abort(401, description="U kunt geen organisaties verwijderen")
        
    if organization_id != organization_id_requester:
        abort(401, description="U kunt geen andere organisaties verwijderen :)")
           
    try:
        om = OrganizationModel()
        rowcount = om.delete_organization(organization_id)
        if rowcount:
            return {
            "success": True,
            "message": "Organisatie verwijderd"
            }, 200
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)