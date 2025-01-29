from flask import Blueprint, jsonify
from models.organization_model import OrganizationModel


api_organization = Blueprint("api_organization", __name__)

# @api_organization.route("/get-organization-details/<organization_id>")
# def get_organization_details(organization_id):
#     organization = {
#         "organization_id": organization_id,
#         "name": "Tech Innovators Inc.",
#         "address": "123 Innovation Drive, Silicon Valley, CA",
#         "industry": "Technology",
#         "employees": 500
#     }
#     return jsonify(organization), 200

@api_organization.route("/get-organization-details/<organization_id>")
def get_organization_details(organization_id):
    organization_model = OrganizationModel()  # Instantiate the model
    response, status_code = organization_model.get_organization(organization_id)
    return jsonify(response), status_code

@api_organization.route("/get-organizations")
def get_organizations():
    organization_model = OrganizationModel()
    response, status_code = organization_model.get_organizations()
    return jsonify(response), status_code