from flask import Flask, render_template, request
from blueprints.api.api_research import api_research
from blueprints.api.api_organization import api_organization
from blueprints.api.api_user import api_user
from blueprints.admin import admin
from blueprints.organization import organization
from blueprints.user import user
from models.user_model import UserModel
from models.organization_model import OrganizationModel

app = Flask(__name__)

app.register_blueprint(api_organization, url_prefix="/api/organization")
app.register_blueprint(api_research, url_prefix="/api/research")
app.register_blueprint(api_user, url_prefix="/api/user")
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(organization, url_prefix="/organisatie")
app.register_blueprint(user, url_prefix="/gebruiker")

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/login", methods=['POST'])
def check_login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    try:
        if role == "organisatie":
            om = OrganizationModel()
            org = om.check_organization_login(email, password)
            if org:
                return {
                    "success": True,
                    "redirect": "/organisatie/"
                    }, 200  
        else:
            um = UserModel()
            user = um.check_user_login(email, password, role)
            if user:
                if role == "ervaringsdeskundige":
                    redirect = "/gebruiker/" 
                elif user["beheerder"]:
                    redirect = "/admin/"
                else:
                    redirect = "/"
                return {
                    "success": True,
                    "redirect": redirect
                    }, 200
 
        return {
            "success": False,
            "message": "Login mislukt, invalide inloggegevens ingevoerd"
            }, 404
    except Exception as e:
        print(e)
        return {
            "success": False,
            "message": "An internal server error occurred"
            }, 500


if __name__ == "__main__":
    app.run(debug=True)