from flask import Blueprint, jsonify


api_organization = Blueprint("api_organization", __name__)

@api_organization.route("/get-organization-details/<organization_id>")
def get_organization_details(organization_id):
    organization = {
        "organization_id": organization_id,
        "name": "Tech Innovators Inc.",
        "address": "123 Innovation Drive, Silicon Valley, CA",
        "industry": "Technology",
        "employees": 500
    }
    return jsonify(organization), 200