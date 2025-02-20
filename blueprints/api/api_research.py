from flask import Blueprint, abort, request, jsonify
from werkzeug.exceptions import HTTPException
from models.research_model import ResearchModel
from models.user_research_model import UserResearchModel
from flask_jwt_extended import get_jwt, get_jwt_identity


api_research = Blueprint('api_research', __name__)

@api_research.route("/", methods=["GET"])
def get_all_research():
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    search_term = request.args.get("zoekterm")
    sort_by = request.args.get("sorteer_op")
    order = request.args.get("volgorde")
    rm = ResearchModel()
    try:
        result = rm.get_all_research(user_email=user_email, role=role, search_term=search_term, sort_by=sort_by, order=order)
        if result is None:
            abort(404, description="Onderzoeken niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Onderzoeken gevonden"
        }), 200
    except HTTPException as e:
        raise e     
    except Exception as e:
        print(e)
        abort(500)
        
@api_research.route("/<research_id>", methods=["GET"])
def get_research(research_id):
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    rm = ResearchModel()
    try:
        result = rm.get_research(research_id=research_id, user_email=user_email, role=role)
        if result is None:
            abort(404, description="Onderzoek niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Onderzoek gevonden"
        }), 200
    except HTTPException as e:
        raise e     
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/", methods=["POST"])
def create_research():
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    rm = ResearchModel()
    try:
        data = request.json
        research_id = rm.create_research(data=data, user_email=user_email, role=role)
        new_research = rm.get_research(research_id=research_id, user_email=user_email, role=role)
        if new_research:
            return jsonify({
                "success": True,
                "data": new_research,
                "message": "Onderzoek toegevoegd"
            }), 201
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/<research_id>", methods=["PUT"])
def update_research(research_id):
    pass

@api_research.route("/<research_id>", methods=["DELETE"])
def delete_research(research_id):
    payload = get_jwt()
    role = payload.get("role")
    rm = ResearchModel()
    try:
        response = rm.delete_research(research_id=research_id, role=role)
        if response:
            return jsonify({
                "success": True,
                "message": "Onderzoek verwijderd"
            }), 201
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