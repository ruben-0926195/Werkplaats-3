from flask import Blueprint, abort, request, jsonify
from werkzeug.exceptions import HTTPException
from models.research_model import ResearchModel
from flask_jwt_extended import get_jwt, get_jwt_identity, jwt_required


api_research = Blueprint('api_research', __name__)

@api_research.route("/", methods=["GET"])
@jwt_required()
def get_all_research():
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    research_type = request.args.get("onderzoektype")
    rm = ResearchModel()
    try:
        result = rm.get_all_research(user_email=user_email, role=role, research_type=research_type)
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
@jwt_required()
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
    pass

@api_research.route("/<research_id>", methods=["PUT"])
def update_research(research_id):
    pass

@api_research.route("/<research_id>", methods=["DELETE"])
def delete_research(research_id):
    pass