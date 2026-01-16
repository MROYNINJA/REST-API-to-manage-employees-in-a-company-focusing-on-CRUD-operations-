
from fastapi import APIRouter
from app.auth_utils import create_token

router = APIRouter()

@router.post("/token")
def login():
    return {"access_token": create_token(), "token_type": "bearer"}
