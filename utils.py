import bcrypt
import os

def generate_api_key():
    return os.urandom(16).hex()

def hash_plain_text(plain_text):
    return bcrypt.hashpw(plain_text.encode(), bcrypt.gensalt())

def verify_plain_text(plain_text, hashed_plain_text):
    return bcrypt.checkpw(plain_text.encode(), hashed_plain_text)