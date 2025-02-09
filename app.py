from flask import Flask
from blueprints import register_blueprints
from middlewares.jwt_auth import jwt, check_jwt_authentication, refresh_jwt
from error_handlers import register_error_handlers
import config


app = Flask(__name__)

app.config.from_object(config.Config)
jwt.init_app(app)
register_blueprints(app)
app.before_request(check_jwt_authentication)
app.after_request(refresh_jwt)
register_error_handlers(app)


if __name__ == "__main__":
    app.run(debug=True)