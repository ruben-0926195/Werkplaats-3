from flask import Blueprint, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.exceptions import HTTPException
from models.user_model import UserModel
from models.organization_model import OrganizationModel


authorization = Blueprint("authorization",
                          __name__,
                          template_folder="../templates")

@authorization.route("/")
def login():
    return render_template("login.html")

@authorization.route("/auth/login", methods=['POST'])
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
                    "message": "Login succesvol",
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
                    abort(404, description="Invalide rol geselecteerd")
                return {
                    "success": True,
                    "message": "Login succesvol",
                    "redirect": redirect
                    }, 200
        abort(404, description="Login mislukt, invalide inloggegevens ingevoerd")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500) 