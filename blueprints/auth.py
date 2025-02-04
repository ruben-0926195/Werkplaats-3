from flask import Blueprint, render_template, request, url_for, session, abort
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort, jsonify
from werkzeug.exceptions import HTTPException
from models.user_model import UserModel
from models.organization_model import OrganizationModel
from constants import ROLES


authorization = Blueprint("authorization",
                          __name__,
                          template_folder="../templates/auth")

@authorization.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("auth/login.html")

    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    try:
        if role not in ROLES:
            abort(404, description="Invalide rol geselecteerd")
            
        if role == "organisatie":
            om = OrganizationModel()
            org = om.check_organization_login(email, password)
            if org is None:
                abort(404, description="Login mislukt, invalide inloggegevens ingevoerd")
                
            if org["status_id"] == 1:
                abort(403, description="De registratie van uw organisatie is nog niet goedgekeurd door een beheerder")
            elif org["status_id"] == 3:
                abort(403, description="De registratie van uw organisatie is afgekeurd door een beheerder")
            else:
                session["user_id"] = org["organisatie_id"]
                session["name"] = org["naam"]
                session["role"] = role
                
                return {
                    "success": True,
                    "message": "Login succesvol",
                    "redirect": "/organisatie/"
                }, 200
        else:
            um = UserModel()
            user = um.check_user_login(email, password, role)
            if user is None:
                abort(404, description="Login mislukt, invalide inloggegevens ingevoerd")
            
            if user["status_id"] == 1:
                abort(403, description="Uw registratie is nog niet goedgekeurd door een beheerder")
            elif user["status_id"] == 3:
                abort(403, description="Uw registratie is afgekeurd door een beheerder")
            else:
                session["user_id"] = user["gebruiker_id"]
                session["name"] = user["voornaam"]
                session["role"] = "admin" if user["beheerder"] else "ervaringsdeskundige"
                
            if session.get("role") == "admin":
                redirect = "/admin/"
            else:
                redirect = "/gebruiker/"
                  
            return {
                "success": True,
                "message": "Login succesvol",
                "redirect": redirect
            }, 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500) 

@authorization.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return {
        "success": True,
        "message": "U bent succesvol uitgelogd",
        "redirect": url_for("authorization.login")
    }, 200