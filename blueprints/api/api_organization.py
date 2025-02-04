from functools import wraps

from flask import Blueprint, request, jsonify
from models.organization_model import OrganizationModel


api_organization = Blueprint("api_organization", __name__)


# def authenticate(f):
#     @wraps(f)
#     def decorated_function(*args, **kwargs):
#         api_key = request.headers.get('X-API-Key')
#
#         if not api_key:
#             return jsonify({'error': 'API key is required'}), 401
#
#         om = OrganizationModel()
#         org = om.validate_api_key(api_key)
#
#         if not org:
#             return jsonify({'error': 'Invalid API key'}), 403
#
#         authenticated_organization_id = org["organisatie_id"]
#
#         organization_id = kwargs.get("organization_id")
#
#         if not organization_id:
#             return jsonify({'error': 'Organization ID is required'}), 400
#
#         if str(authenticated_organization_id) != str(organization_id):
#             return jsonify({'error': 'Access denied to this organization'}), 403
#
#         return f(*args, **kwargs)
#
#     return decorated_function

@api_organization.route("/get-organization/<organization_id>", methods=['GET'])
def get_organization(organization_id):  # Expect organization_id explicitly
    organization_model = OrganizationModel()
    try:
        response = organization_model.get_organization(organization_id)
        if not response:
            return {
                "data": None,
                "message": "Organization not found"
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

# @api_organization.route("/update-organization/<organization_id>", methods=["PUT"])
# @authenticate
# def update_organization(organization_id):
#     organization_model = OrganizationModel()
#     try:
#         data = request.get_json()
#         if not data:
#             return {
#                 "data": None,
#                 "message": "No data provided"
#             }, 400
#
#         update_result = organization_model.update_organization(organization_id, data)
#
#         if not update_result:
#             return {
#                 "data": None,
#                 "message": "Organization not found or update failed"
#             }, 404
#
#         return {
#             "data": update_result,
#             "message": "Organization updated successfully"
#         }, 200
#     except Exception:
#         return {
#             "data": None,
#             "message": "An internal server error occurred"
#         }, 500

# @api_organization.route("/register-organization", methods=["POST"])
# def register_organization():
#     try:
#         data = request.get_json()
#         required_fields = [
#             "name", "organisation_type", "website", "description",
#             "contact_person", "email", "telephone_number",
#             "status_id", "password"
#         ]
#
#         for field in required_fields:
#             if field not in data:
#                 return {
#                     "data": None,
#                     "message": f"Missing required field: {field}"
#                 }, 400
#
#         organization_model = OrganizationModel()
#         success, api_key = organization_model.create_organization(
#             data["name"], data["organisation_type"], data["website"], data["description"],
#             data["contact_person"], data["email"], data["telephone_number"],
#             data["status_id"], data["password"]
#         )
#
#         if not success:
#             return {
#                 "data": None,
#                 "message": "Failed to register organization"
#             }, 500
#
#         return {
#             "data": {"api_key": api_key},  # Return API key only
#             "message": "Organization registered successfully"
#         }, 201
#
#     except Exception as e:
#         return {
#             "data": None,
#             "message": f"An internal server error occurred: {str(e)}"
#         }, 500
#
# @api_organization.route("/get-organization-details/<organization_id>", methods=["GET"])
# def get_organization_details(organization_id):
#     organization_model = OrganizationModel()  # Instantiate the model
#     try:
#         response = organization_model.get_organization(organization_id)
#         if not response:
#             return {
#                 "data":None,
#                 "message": "Organization not found"
#         }, 404
#         return {
#             "data": response,
#             "message": "Organization found"
#         }, 200
#     except Exception:
#         return {
#             "data": None,
#             "message": "An internal server error occurred"
#         }, 500
#
# @api_organization.route("/get-organizations", methods=["GET"])
# def get_organizations():
#     organization_model = OrganizationModel()
#     try:
#         response = organization_model.get_organizations()
#         return {
#             "data": response,
#             "message": "Organizations retrieved successfully"
#         }, 200
#     except Exception:
#         return {
#             "data": None,
#             "message": "An internal server error occurred"
#         }, 500

# @api_organization.route("/create-organization", methods=["POST"])
# def create_organization():
#     try:
#         data = request.get_json()
#         organization_model = OrganizationModel()
#         response = organization_model.create_organization(
#             data["organisatie_type"], data["website"], data["description"],
#             data["contact_person"], data["email"], data["telephone_number"],
#             data["status_id"], data["password"]
#         )
#         return {
#             "data": response,
#             "message": "Organization created successfully"
#         }, 201
#     except KeyError as e:
#         return {
#             "data": None,
#             "message": f"Missing required field: {str(e)}"
#         }, 400
#     except Exception:
#         return {
#             "data": None,
#             "message": "An internal server error occurred"
#         }, 500

#
# @api_organization.route("/delete-organization/<organization_id>", methods=["DELETE"])
# def delete_organization(organization_id):
#     organization_model = OrganizationModel()
#     try:
#         response = organization_model.delete_organization(organization_id)
#         if not response:
#             return {
#                 "message": "Organization not found"
#             }, 404
#         return {
#             "message": "Organization deleted successfully"
#         }, 200
#     except Exception:
#         return {
#             "message": "An internal server error occurred"
#         }, 500
