from fastapi import APIRouter
from models.user import User

router = APIRouter()

fake_users_db = []


@router.get("/users", response_model=list[User])
def list_users():
    return fake_users_db
