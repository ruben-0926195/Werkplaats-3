from flask import Flask
from blueprints.api.api_research import api_research
from blueprints.api.api_organization import api_organization
from blueprints.api.api_user import api_user
from blueprints.admin import admin
from blueprints.organization import organization
from blueprints.user import user
from blueprints.auth import authorization


app = Flask(__name__)

app.register_blueprint(api_organization, url_prefix="/api/organization")
app.register_blueprint(api_research, url_prefix="/api/research")
app.register_blueprint(api_user, url_prefix="/api/user")
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(organization, url_prefix="/organisatie")
app.register_blueprint(user, url_prefix="/gebruiker")
app.register_blueprint(authorization)

@app.errorhandler(403)
def handle_403_forbidden(error):
    message = error.description if error.description != "The server understood the request, but refuses to authorize it." else "Toegang geweigerd"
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