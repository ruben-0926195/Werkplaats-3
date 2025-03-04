from flask import Blueprint, render_template
from models.research_model import ResearchModel
from flask_jwt_extended import get_jwt, get_jwt_identity



organization = Blueprint("organization",
                         __name__,
                         template_folder="../templates/organization")

@organization.route('/')
def dashboard():
    return render_template("organization/dashboard.html")

@organization.route('/onderzoek/<research_id>')
def details_research(research_id):
    id = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    return render_template("organization/research_details.html", research_id=research_id, org_id=id, role=role)

@organization.route("/nieuw")
def new_research():
    return render_template("organization/research_new.html")
