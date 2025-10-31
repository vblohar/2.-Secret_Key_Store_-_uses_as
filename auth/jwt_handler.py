from datetime import datetime
import jwt
from config.settings import SECRET_KEY, ALGORITHM, get_token_expiry


def create_access_token(data: dict):
    """Generate a JWT Token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + get_token_expiry()
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verify_access_token(token: str):
    """Verify a JWT Token"""
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded
    except jwt.ExpiredSignatureError:
        return {"error": "Token expired"}
    except jwt.InvalidTokenError:
        return {"error": "Invalid token"}