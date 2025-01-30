from flask import Blueprint
from models.research_model import ResearchModel


api_research = Blueprint('api_research', __name__)

@api_research.route("/get-research-details/<research_id>")
def get_research(research_id):
    rm = ResearchModel()
    try:
        result = rm.get_research(research_id)
        if result:
            return {
                "data": result,
                "message": "Research found"
                }, 200
        else:
            return {
                "data": None,
                "message": "Research not found"
                }, 404
    except Exception:
        return {
            "data": None,
            "message": "An internal server error occurred"
            }, 500