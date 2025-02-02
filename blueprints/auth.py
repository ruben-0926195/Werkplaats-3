from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.exceptions import HTTPException
from models.user_model import UserModel
from models.organization_model import OrganizationModel
from constants import ROLES


authorization = Blueprint("authorization",
                          __name__,
                          template_folder="../templates")

@authorization.route("/")
def login():
    return render_template("login.html")

@authorization.route('/register', methods=['GET', 'POST'])
def register_user_route():
    if request.method == 'POST':
        return register_user()
    return render_template("auth/register.html")

# TODO WIP
def register_user():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    first_name = data.get("first_name")
    middle_name = data.get("middle_name")
    last_name = data.get("last_name")
    birthdate = data.get("birthdate")
    gender = data.get("gender")
    postalcode = data.get("postalcode")
    print('data', data)

    try:
        um = UserModel()
        resp = um.create_user(email, password, first_name, middle_name, last_name, birthdate, gender, postalcode)
        print('resp', resp)

        return {
            "success": True,
            "message": "Registratie succesvol",
            "redirect": "/auth/"
        }, 200
    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }, 500

@authorization.route("/auth/login", methods=['POST'])
def check_login():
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
                
            if role == "admin":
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
        
@authorization.route("/logout")
def logout():
    session.clear()
    return {
        "success": True,
        "message": "U bent succesvol uitgelogd",
        "redirect": url_for("authorization.login")
    }, 200