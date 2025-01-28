from flask import Blueprint, jsonify
from models.research_model import ResearchModel


api_research = Blueprint('api_research', __name__)

@api_research.route("/get-all-researches")
def get_all_researches():
    researches = [
        {
            "id": 1,
            "title": "Research on AI in Healthcare",
            "author": "John Doe",
            "year": 2023
        },
        {
            "id": 2,
            "title": "Advancements in Quantum Computing",
            "author": "Jane Smith",
            "year": 2022
        },
        {
            "id": 3,
            "title": "Climate Change and Renewable Energy",
            "author": "Alice Johnson",
            "year": 2021
        }
    ]
    return jsonify(researches), 200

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