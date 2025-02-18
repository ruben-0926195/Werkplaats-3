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
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        data = request.json
        organization_id = om.create_organization(data=data, role=role)
        new_organization = om.get_organization(organization_id=organization_id, role=role)
        if new_organization:
            return jsonify({
                "success": True,
                "data": new_organization,
                "message": "Organisatie toegevoegd"
            }), 201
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
    
    if role != "organisatie":
        abort(401, description="U kunt geen organisaties verwijderen")
        
    if organization_id != organization_id_requester:
        abort(401, description="U kunt geen andere organisaties verwijderen :)")
        
    om = OrganizationModel()
    try:
        data = request.json
        updated = om.update_organization(organization_id=organization_id, data=data, role=role)
        if not updated:
            abort(404, description="Organisatie niet gevonden of niet bijgewerkt")
        return jsonify({
            "success": True,
            "data": updated,
            "message": "Organisatie bijgewerkt"
        }), 200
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