from flask import Blueprint, request, jsonify, abort
from models.organization_model import OrganizationModel
from werkzeug.exceptions import HTTPException


api_organization = Blueprint("api_organization", __name__)


@api_organization.route("/get-organization/<organization_id>", methods=['GET'])
def get_organization(organization_id):
    organization_model = OrganizationModel()
    try:
        response = organization_model.get_organization(organization_id)
        if not response:
            return abort(404)
        return {
            "data": response,
            "message": "Organization found"
        }, 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)