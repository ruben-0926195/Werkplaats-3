from flask import Blueprint, abort, request
from werkzeug.exceptions import HTTPException
from models.research_model import ResearchModel
from models.user_research_model import UserResearchModel
from flask_jwt_extended import get_jwt, get_jwt_identity


api_research = Blueprint('api_research', __name__)

@api_research.route("/", methods=["GET"])
def get_all_research():
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    search_term = request.args.get("zoekterm")
    sort_by = request.args.get("sorteer_op")
    order = request.args.get("volgorde", "ASC")
    
    try:
        rm = ResearchModel()
        result = rm.get_all_research(id=id,
                                     role=role,
                                     search_term=search_term,
                                     sort_by=sort_by,
                                     order=order)
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Onderzoeken gevonden"
            }, 200
        abort(404, description="Onderzoeken niet gevonden")
    except HTTPException as e:
        raise e     
    except Exception as e:
        print(e)
        abort(500)
        
@api_research.route("/<research_id>", methods=["GET"])
def get_research(research_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    try:
        rm = ResearchModel()
        result = rm.get_research(research_id, id, role)
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Onderzoek gevonden"
            }, 200
        abort(404, description="Onderzoek niet gevonden")
    except HTTPException as e:
        raise e     
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/", methods=["POST"])
def create_research():
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    data = request.get_json()
    
    if role != "organisatie":
        abort(401, description="U kunt geen onderzoeken aanmaken")
        
    try:
        rm = ResearchModel()
        last_row_id = rm.create_research(data=data, id=id)
        if last_row_id:
            return {
                "success": True,
                "data": last_row_id,
                "message": "Onderzoek toegevoegd"
            }, 201
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/<research_id>", methods=["PUT"])
def update_research(research_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    data = request.get_json()
    
    if role != "organisatie":
        abort(401, description="U kunt geen onderzoeken wijzigen")
        
    try:
        rm = ResearchModel()
        rowcount = rm.update_research(data=data,
                                      research_id=research_id,
                                      id=id)
        if rowcount:
            return {
                "success": True,
                "message": "Wijzigingen voor dit onderzoek zijn opgeslagen"
            }, 200
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/<research_id>", methods=["DELETE"])
def delete_research(research_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    
    if role != "organisatie":
        abort(401, description="U kunt geen onderzoeken verwijderen")
           
    try:
        rm = ResearchModel()
        response = rm.delete_research(research_id, id)
        if response:
            return {
                "success": True,
                "message": "Onderzoek verwijderd"
            }, 201
        abort(500, description="Er ging iets mis tijdens het verwerken van uw verzoek.")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/<research_id>/join", methods=["POST"])
def join_research(research_id):
    payload = get_jwt()
    user_email = payload.get("sub")
    role = payload.get("role")
    urm = UserResearchModel()

    try:
        response = urm.create_user_research(research_id=research_id, user_email=user_email, role=role)
        if response:
            return jsonify({
                "success": True,
                "message": "Gebruiker op onderzoek aangemeld"
            }), 201
        if response is False:
            return jsonify({
                "success": False,
                "message": "Gebruiker is al toegevoegd aan onderzoek"
            }), 409
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)