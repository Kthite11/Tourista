from fastapi import APIRouter, HTTPException, status

from app.schemas import LoginIn, TokenOut
from app.security import create_access_token


router = APIRouter()


# Seed users for initial development before full user persistence is added.
FAKE_USERS = {
    "tourist@example.com": {"password": "tourist123", "role": "tourist"},
    "company@example.com": {"password": "company123", "role": "company"},
    "admin@example.com": {"password": "admin123", "role": "admin"},
}


@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn) -> TokenOut:
    user = FAKE_USERS.get(payload.email)
    if not user or user["password"] != payload.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(subject=payload.email)
    return TokenOut(access_token=token)
