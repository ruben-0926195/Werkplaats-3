from datetime import timedelta


class Config:
    JWT_SECRET_KEY = "temp_key"
    JWT_TOKEN_LOCATION = ["cookies", "headers"]
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_COOKIE_CSRF_PROTECT = False
    JWT_VERIFY_SUB = False