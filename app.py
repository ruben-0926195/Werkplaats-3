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


if __name__ == "__main__":
    app.run(debug=True)