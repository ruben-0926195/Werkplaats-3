from flask import Blueprint, url_for, session, abort, jsonify
from werkzeug.exceptions import HTTPException

components = Blueprint("components",
                          __name__,
                          template_folder="../templates/components")

@components.route("/navbar")
def navbar():
    try:
        if session.get("role"):
            role = session.get("role")
            nav_selection = {
                "ervaringsdeskundige": {
                    "dashboard": url_for("user.dashboard"),
                    "logout": url_for("authorization.logout")
                    },
                "organisatie": {
                    "dashboard": url_for("organization.dashboard"),
                    "logout": url_for("authorization.logout")
                    },
                "admin": {
                    "dashboard": url_for("admin.dashboard"),
                    "logout": url_for("authorization.logout")
                    }
            }
            return jsonify(nav_selection.get(role)), 200
        else:   
            abort(404)     
    except HTTPException as e:
        raise e
    except Exception as e:
        print(e)
        abort(500) 