import bcrypt

def hash_plain_text(plain_text):
    return bcrypt.hashpw(plain_text.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_plain_text(plain_text, hashed_plain_text):
    return bcrypt.checkpw(plain_text.encode("utf-8"), hashed_plain_text.encode("utf-8"))