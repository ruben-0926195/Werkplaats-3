from flask import Blueprint, render_template, request, url_for, abort, session
from werkzeug.exceptions import HTTPException
from models.user_model import UserModel
from models.organization_model import OrganizationModel
from models.jwt_model import JWTModel
from constants import ROLES
from flask_jwt_extended import create_access_token, get_jti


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
                abort(401)
                
            if org["status"].lower() == "nieuw":
                abort(403, description="De registratie van uw organisatie is nog niet goedgekeurd door een beheerder")
            elif org["status"].lower() == "afgekeurd":
                abort(403, description="De registratie van uw organisatie is afgekeurd door een beheerder")
            else:
                session["user_id"] = org["organisatie_id"]
                session["role"] = role
                
                access_token = create_access_token(
                    identity=email,
                    additional_claims={"role":role}
                    )
                
                return {
                    "success": True,
                    "message": "Login succesvol",
                    "access_token": access_token,
                    "redirect": "/organisatie/"
                }, 200
                
        else:
            um = UserModel()
            user = um.check_user_login(email, password, role)
            if user is None:
                abort(401)
            
            if user["status"].lower() == "nieuw":
                abort(403, description="Uw registratie is nog niet goedgekeurd door een beheerder")
            elif user["status"].lower() == "afgekeurd":
                abort(403, description="Uw registratie is afgekeurd door een beheerder")
            else:
                user_role = "admin" if user["beheerder"] else "ervaringsdeskundige"
                redirect = "/admin/" if user_role == "admin" else "/gebruiker/"
                    
                session["user_id"] = user["gebruiker_id"]
                session["role"] = user_role
                
                access_token = create_access_token(
                    identity=email,
                    additional_claims={"role": user_role}
                    )
                
                return {
                    "success": True,
                    "message": "Login succesvol",
                    "access_token": access_token,
                    "redirect": redirect
                }, 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500) 

@authorization.route("/logout")
def logout():
    response = {
        "success": True,
        "message": "U bent succesvol uitgelogd",
        "redirect": url_for("authorization.login")
    }
    
    if session.get("user_id"):
        session.clear()
        
    auth_header = request.headers.get('Authorization')
    if auth_header:
        try:
            token = auth_header.split(" ")[1]
            jti = get_jti(token)
            if jti:
                jwtm = JWTModel()
                jwtm.add_to_blacklist(jti)
        except RuntimeError:
            pass
        except Exception as e:
            print(e)
            pass

    return response, 200   