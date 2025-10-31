from dotenv import load_dotenv
import os
from datetime import timedelta

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))
print(ACCESS_TOKEN_EXPIRE_MINUTES)


def get_token_expiry():
    return timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
