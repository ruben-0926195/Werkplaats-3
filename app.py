from flask import Flask, redirect, url_for, request, session, abort
from blueprints.api.api_research import api_research
from blueprints.api.api_organization import api_organization
from blueprints.api.api_user import api_user
from blueprints.admin import admin
from blueprints.organization import organization
from blueprints.user import user
from blueprints.auth import authorization
from blueprints.components import components
from models.organization_model import OrganizationModel
from constants import USER_ROUTES, ORGANIZATION_ROUTES, ADMIN_ROUTES, API_ROUTES, PROTECTED_ROUTES


app = Flask(__name__)
app.config['SECRET_KEY'] = "temp_key"

app.register_blueprint(api_organization, url_prefix="/api/organization")
app.register_blueprint(api_research, url_prefix="/api/research")
app.register_blueprint(api_user, url_prefix="/api/user")
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(organization, url_prefix="/organisatie")
app.register_blueprint(user, url_prefix="/gebruiker")
app.register_blueprint(components, url_prefix="/components")
app.register_blueprint(authorization)

@app.route("/")
def redirect_to_login():
    return redirect(url_for("authorization.login"))

@app.before_request
def authorization():
    if request.endpoint not in PROTECTED_ROUTES:
        return
    
    user = session.get("user_id")
    role = session.get("role", None)

    if request.endpoint in API_ROUTES:
        if role == "admin":
            return

        api_key = request.headers.get("X-API-Key")
        if api_key:
            om = OrganizationModel()
            org = om.validate_api_key(api_key)
            if org:
                organization_id_from_key = str(org.get("organisatie_id")).strip()
                if request.endpoint and request.endpoint.startswith("api_organization.get_organization"):
                    requested_org_id = str(request.view_args.get("organization_id")).strip()
                    if organization_id_from_key != requested_org_id:
                        abort(403)
                return
        elif not user:
            abort(403)
        elif role == "ervaringsdeskundige" and request.endpoint.startswith("api_organization."):
            abort(403)
        return
    
    if not user:
        abort(403)
        
    if role == "admin":
        return
        
    if request.endpoint in ADMIN_ROUTES:
        abort(403)
        
    if role == "ervaringsdeskundige" and request.endpoint not in USER_ROUTES:
        abort(403)
        
    if role == "organisatie" and request.endpoint not in ORGANIZATION_ROUTES:
        abort(403)  
            
@app.errorhandler(403)
def handle_403_forbidden(error):
    message = error.description if error.description != "You don't have the permission to access the requested resource. It is either read-protected or not readable by the server." else "Toegang geweigerd"
    return {
        "success": False,
        "data": None,
        "message": message
        }, 403

@app.errorhandler(404)
def handle_404_not_found(error):
    message = error.description if error.description != "The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again." else "Geen resultaten gevonden"
    return {
        "success": False,
        "data": None,
        "message": message
        }, 404
    
@app.errorhandler(405)
def handle_405_method_not_allowed(error):
    message = error.description if error.description != "The method is not allowed for the requested URL." else "Methode niet toegestaan"
    return {
        "success": False,
        "data": None,
        "message": message
        }, 405
    
@app.errorhandler(500)
def handle_500_server_error(error):
    message = error.description if error.description != "The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application." else "Server error"
    return {
        "success": False,
        "data": None,
        "message": message
        }, 500
    

if __name__ == "__main__":
    app.run(debug=True)