from fastapi import APIRouter, HTTPException
from auth.jwt_handler import create_access_token, verify_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.get("/token")
def generate_token(username: str):
    token = create_access_token({"sub": username})
    return {"access_token": token}


@router.get("/verify")
def verify_token(token: str):
    decoded = verify_access_token(token)
    if "error" in decoded:
        raise HTTPException(status_code=401, detail=decoded["error"])
    return {"user": decoded["sub"], "status": "valid"}
