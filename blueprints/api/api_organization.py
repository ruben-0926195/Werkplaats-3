from flask import Blueprint, request, jsonify, abort, render_template
from models.organization_model import OrganizationModel
from werkzeug.exceptions import HTTPException
from flask_jwt_extended import get_jwt, get_jwt_identity


api_organization = Blueprint("api_organization", __name__)


@api_organization.route("/", methods=["GET"])
def get_organizations():
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        result = om.get_organizations(role=role)
        if result is None:
            abort(404, description="Organisaties niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Organisaties gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["GET"])
def get_organization(organization_id):
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        result = om.get_organization(organization_id=organization_id, role=role)
        if result is None:
            abort(404, description="Organisatie niet gevonden")
        return jsonify({
            "success": True,
            "data": result,
            "message": "Organisatie gevonden"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/new")
def new_organization():
    return render_template("organization_new.html")

@api_organization.route("/", methods=["POST"])
def add_organization():
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        data = request.json
        organization_id = om.add_organization(data=data, role=role)
        new_organization = om.get_organization(organization_id=organization_id, role=role)
        if new_organization:
            return jsonify({
                "success": True,
                "data": new_organization,
                "message": "Organisatie toegevoegd"
            }), 201
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)


@api_organization.route("/edit/<organization_id>")
def edit_organization(organization_id):
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    organization = om.get_organization(organization_id=organization_id, role=role)

    if not organization:
        abort(404, description="Organisatie niet gevonden")

    return render_template("organization_edit.html", organization=organization)

@api_organization.route("/<organization_id>", methods=["PATCH"])
def update_organization(organization_id):
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        data = request.json
        updated = om.update_organization(organization_id=organization_id, data=data, role=role)
        if not updated:
            abort(404, description="Organisatie niet gevonden of niet bijgewerkt")
        return jsonify({
            "success": True,
            "data": updated,
            "message": "Organisatie bijgewerkt"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)

@api_organization.route("/<organization_id>", methods=["DELETE"])
def delete_organization(organization_id):
    payload = get_jwt()
    role = payload.get("role")
    om = OrganizationModel()
    try:
        deleted = om.delete_organization(organization_id=organization_id, role=role)
        if not deleted:
            abort(404, description="Organisatie niet gevonden of niet verwijderd")
        return jsonify({
            "success": True,
            "message": "Organisatie verwijderd"
        }), 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)