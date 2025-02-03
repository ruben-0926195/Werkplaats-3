from functools import wraps
from flask import Blueprint, abort, request, jsonify
from werkzeug.exceptions import HTTPException
from models.organization_model import OrganizationModel
from models.research_model import ResearchModel


api_research = Blueprint('api_research', __name__)

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get("X-API-KEY")

        om = OrganizationModel()

        if not api_key or not om.validate_api_key(api_key):
            return jsonify({"error": "Unauthorized: Invalid or missing API key"}), 401

        return f(*args, **kwargs)

    return decorated_function

@api_research.route("/get-research-details/<research_id>")
def get_research(research_id):
    rm = ResearchModel()
    try:
        result = rm.get_research(research_id)
        if result is None:
            abort(404, description="Onderzoek niet gevonden")
        return {
            "success": True,
            "data": result,
            "message": "Onderzoek gevonden"
        }, 200   
    except HTTPException as e:
        raise e     
    except Exception as e:
        print(e)
        abort(500)

@api_research.route("/get-research-details/<research_id>" )
@require_api_key
def get_research_details(research_id):
    rm = ResearchModel()
    try:
        response = rm.get_research(research_id)
        if not response:
            return {
                "data":None,
                "message": "Research not found"
        }, 404
        return {
            "data": response,
            "message": "Organization found"
        }, 200
    except Exception:
        return {
            "data": None,
            "message": "An internal server error occurred"
        }, 500

@api_research.route("/get-researches", methods=["GET"])
@require_api_key
def get_researches():
    rm = ResearchModel()
    try:
        response = rm.get_researches()
        return {
            "data": response,
            "message": "Organizations retrieved successfully"
        }, 200
    except Exception:
        return {
            "data": None,
            "message": "An internal server error occurred"
        }, 500