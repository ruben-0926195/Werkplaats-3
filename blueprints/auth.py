from flask import Blueprint, render_template, request, url_for, abort, make_response, jsonify, redirect
from models.user_model import UserModel
from models.disability_model import DisabilityModel
from models.organization_model import OrganizationModel
from models.jwt_model import JWTModel
from constants import ROLES
from flask_jwt_extended import create_access_token, get_jwt, set_access_cookies, unset_access_cookies, jwt_required
from werkzeug.exceptions import HTTPException


authorization = Blueprint("authorization",
                          __name__,
                          template_folder="../templates/auth")

@authorization.route("/")
def redirect_to_login():
    return redirect(url_for("authorization.login"))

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
                abort(403, description="De registratie van uw organisatie is nog niet goedgekeurd door een beheerder.")
            elif org["status"].lower() == "afgekeurd":
                abort(403, description="De registratie van uw organisatie is afgekeurd door een beheerder.")
            else:
                access_token = create_access_token(
                    identity=email,
                    additional_claims={"role":role}
                    )
                
                response = make_response({
                    "success": True,
                    "message": "Login succesvol",
                    "redirect": "/organisatie/",
                    "access_token": access_token
                })
                
                set_access_cookies(response, access_token)
                return response, 200
                
        else:
            um = UserModel()
            user = um.check_user_login(email, password, role)
            if user is None:
                abort(401)
            
            if user["status"].lower() == "nieuw":
                abort(403, description="Uw registratie is nog niet goedgekeurd door een beheerder.")
            elif user["status"].lower() == "afgekeurd":
                abort(403, description="Uw registratie is afgekeurd door een beheerder.")
            else:
                user_role = "admin" if user["beheerder"] else "ervaringsdeskundige"
                redirect = "/admin/" if user_role == "admin" else "/gebruiker/"
                    
                access_token = create_access_token(
                    identity=email,
                    additional_claims={"role": user_role}
                    )
 
                response = make_response({
                    "success": True,
                    "message": "Login succesvol",
                    "redirect": redirect,
                    "access_token": access_token
                })
                
                set_access_cookies(response, access_token)
                return response, 200
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500) 

@authorization.route("/logout")
@jwt_required()
def logout():
    response = {
        "success": True,
        "message": "U bent succesvol uitgelogd",
        "redirect": url_for("authorization.login")
    }
    
    try:
        payload = get_jwt()
        jti = payload.get("jti")
        if jti:
            jwtm = JWTModel()
            jwtm.add_to_blacklist(jti)
            unset_access_cookies(jsonify(response))
    except RuntimeError:
        pass
    except Exception as e:
        print(e)
        pass
    
    return response, 200 
  
@authorization.route('/registreren/', methods=['GET', 'POST'])
def register_user_route():
    if request.method == 'GET':
        dm = DisabilityModel()
        disabilities = dm.get_disabilities()
        return render_template("auth/register.html", beperkingen=disabilities)
    
    if request.method == "POST":
        data = request.get_json().get("data", {})

        user_data = {
            'email': data.get("email"),
            'wachtwoord': data.get("wachtwoord"),
            'voornaam': data.get("voornaam"),
            'tussenvoegsel': data.get("tussenvoegsel") or None,
            'achternaam': data.get("achternaam"),
            'geboortedatum': data.get("geboortedatum"),
            'geslacht': data.get("geslacht"),
            'postcode': data.get("postcode"),
            'telefoonnummer': data.get("telefoonnummer"),
            'introductie': data.get("introductie"),
            'beperkingen': data.get("beperkingen"),
            'hulpmiddelen': data.get("hulpmiddelen"),
            'contact_voorkeur': data.get("contact_voorkeur"),
            'onderzoektype_voorkeur': data.get("onderzoektype_voorkeur", None),
            'heeft_voogd': data.get("heeft_voogd"),
            'naam_voogd': data.get("naam_voogd") if data.get("heeft_voogd") else None,
            'email_voogd': data.get("email_voogd") if data.get("heeft_voogd") else None,
            'telefoonnummer_voogd': data.get("telefoonnummer_voogd") if data.get("heeft_voogd") else None,
            'status': 'nieuw',
            'voorwaarden_akkoord': data.get("voorwaarden_akkoord")
        }

        if user_data['onderzoektype_voorkeur']:
            user_data['onderzoektype_voorkeur'] = ",".join(user_data['onderzoektype_voorkeur'])

        try:
            um = UserModel()
            resp = um.create_user(**user_data)

            if not resp:
                return abort(500, description="Registratie mislukt")

            return {
                "success": True,
                "message": "Registratie succesvol",
                "redirect": "/gebruiker/"
            }, 200
        except Exception as e:
            return abort(500, description=f"Registratie mislukt, ${e}")