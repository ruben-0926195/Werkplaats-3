from flask import Blueprint, render_template, abort

from models.disability_model import DisabilityModel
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
    dm = DisabilityModel()
    disabilities = dm.get_disabilities()
    return render_template("organization/research_new.html", disabilities=disabilities)

# TODO: delete old update functionality code?
@organization.route("/bewerk/<research_id>")
def update_research(research_id):
    user_email = get_jwt_identity()
    payload = get_jwt()
    role = payload.get("role")
    rm = ResearchModel()
    research = rm.get_research(research_id=research_id, user_email=user_email, role=role)
    if not research:
        return ":)"

    return render_template("organization/research_update.html", research=research)
