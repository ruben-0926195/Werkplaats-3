from flask_jwt_extended import JWTManager, verify_jwt_in_request, get_jwt, create_access_token, get_jwt_identity, set_access_cookies
from models.jwt_model import JWTModel
from flask import abort, request
from constants import USER_ROUTES, ORGANIZATION_ROUTES, ADMIN_ROUTES, COMPONENTS_ROUTES, PROTECTED_API_ROUTES, PROTECTED_ROUTES
from datetime import datetime, timedelta, timezone

jwt = JWTManager()

def check_jwt_authentication():
    if request.endpoint in PROTECTED_ROUTES:
        try:
            verify_jwt_in_request()
            payload = get_jwt()
            jti = payload.get("jti")
            jwtm = JWTModel()
            
            if jwtm.get_from_blacklist(jti):
                abort(401)

            role = payload.get("role")
            if not role:
                abort(403)
                
            if request.endpoint not in PROTECTED_API_ROUTES:
                if role == "admin":
                    return
                
                if request.endpoint in ADMIN_ROUTES:
                    abort(403)
                    
                if request.endpoint in COMPONENTS_ROUTES:
                    return
                
                if role == "ervaringsdeskundige" and request.endpoint not in USER_ROUTES :
                    abort(403)
                    
                if role == "organisatie" and request.endpoint not in ORGANIZATION_ROUTES:
                    abort(403)  
        except Exception as e:
            print(e)
            abort(401)

def refresh_jwt(response):
    """
    Get token expiration time -> Calculate current time -> If token expires within 15 minutes, add current tokenID to blacklist and give a new token in response -> Else just return the response from the function that preceded this after_request
    """
    try:
        payload = get_jwt()
        exp_timestamp = payload.get("exp")
        now = datetime.now(timezone.utc)
        target_timestamp = datetime.timestamp(now + timedelta(minutes=15))
        if target_timestamp > exp_timestamp:
            jti = payload.get("jti")
            if jti:
                jwtm = JWTModel()
                jwtm.add_to_blacklist(jti)
                
            access_token = create_access_token(
                identity=get_jwt_identity(),
                additional_claims={"role": payload.get("role")}
            )
            set_access_cookies(response, access_token)
        return response
    except (RuntimeError, KeyError):
        return response