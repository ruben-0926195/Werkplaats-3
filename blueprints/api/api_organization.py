from flask import Blueprint, request, abort
from models.organization_model import OrganizationModel
from werkzeug.exceptions import HTTPException
from flask_jwt_extended import get_jwt, get_jwt_identity


api_organization = Blueprint("api_organization", __name__)


@api_organization.route("/", methods=["GET"])
def get_all_organization():
    payload = get_jwt()
    role = payload.get("role")
    
    if role != "admin":
        abort(401, description="U kunt geen overzicht krijgen van alle organisaties")
        
    search_term = request.args.get("zoekterm")
    sort_by = request.args.get("sorteer_op")
    order = request.args.get("volgorde", "ASC")
    
    try:
        om = OrganizationModel()
        result = om.get_all_organization(search_term, sort_by, order)
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Organisaties gevonden"
            }, 200
        return {
            "success": False,
            "message": "Organisaties niet gevonden"
        }, 200 
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["GET"])
def get_organization(organization_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    if role != "organisatie" and role != "admin":
        abort(401, description="U kunt geen gegevens van deze organisatie ophalen.")
        
    if role == "organisatie" and id != int(organization_id):
        abort(401, description="U kunt geen gegevens van deze organisatie ophalen.")
    
    try:
        om = OrganizationModel()
        result = om.get_organization(organization_id)
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Organisatie gevonden"
            }, 200
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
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
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["PUT", "PATCH"])
def update_organization(organization_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    data = request.get_json()
    
    if role == "organisatie" and id != int(organization_id):
        abort(401, description="U kunt geen andere organisaties wijzigen :)")
    elif role == "ervaringsdeskundige":
        abort(401, description="U kunt geen organisatie wijzigen")
        
    try:
        om = OrganizationModel()
        rowcount = 0
        if role == "admin":
            rowcount = om.update_organization_status(organization_id, data)
        else:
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
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    if role != "organisatie":
        abort(401, description="U kunt geen organisaties verwijderen")
        
    if id != int(organization_id):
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