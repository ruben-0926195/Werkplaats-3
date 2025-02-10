from flask import Blueprint, render_template, abort
from models.organization_model import OrganizationModel
from flask_jwt_extended import get_jwt, get_jwt_identity


organization = Blueprint("organization",
                         __name__,
                         template_folder="../templates/organization")

@organization.route('/')
def dashboard():
    return render_template("organization/dashboard.html")

@organization.route("/onderzoek")
def new_research():
    return render_template("research_new.html")

# @organization.route("/")
# def new_organization():
#     return render_template("organization_new.html")
#
# @organization.route("/edit/<organization_id>")
# def edit_organization(organization_id):
#     payload = get_jwt()
#     role = payload.get("role")
#     om = OrganizationModel()
#     organization = om.get_organization(organization_id=organization_id, role=role)
#
#     if not organization:
#         return render_template("organization_edit.html", message="Organisatie niet gevonden")
#
#     return render_template("organization_edit.html", organization=organization)