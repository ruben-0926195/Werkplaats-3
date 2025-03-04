from flask import Blueprint, abort
from werkzeug.exceptions import HTTPException
from flask_jwt_extended import get_jwt

from models.disability_model import DisabilityModel

api_disability = Blueprint("api_disability", __name__)


@api_disability.route("/", methods=["GET"])
def get_all_disabilities():
    payload = get_jwt()
    role = payload.get("role")

    # if role != "admin" or role != "organisatie":
    #     abort(401, description="U kunt geen overzicht krijgen van alle beperkingen")
    try:
        dm = DisabilityModel()
        result = dm.get_disabilities()
        if result:
            return {
                "success": True,
                "data": result,
                "message": "Beperkingen gevonden"
            }, 200
        abort(404, description="Beperkingen niet gevonden")
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500)
