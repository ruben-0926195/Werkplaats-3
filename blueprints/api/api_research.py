from flask import Blueprint, abort
from models.research_model import ResearchModel


api_research = Blueprint('api_research', __name__)

@api_research.route("/get-research-details/<research_id>")
def get_research(research_id):
    rm = ResearchModel()
    try:
        result = rm.get_research(research_id)
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Onderzoek gevonden"
                }, 200
        else:
            abort(404, description="Onderzoek niet gevonden")
    except Exception:
        abort(500)