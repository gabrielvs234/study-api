from fastapi import APIRouter
from models.user import User
from services import user_service

router = APIRouter()

@router.post("/users")
def create_user(user: User):
    return user_service.create_user(user)

@router.get("/users")
def get_users():
    return user_service.get_users()

@router.get("/users/{id}")
def get_user(id: int):
    return user_service.get_user(id)

@router.put("/users/{id}")
def update_user(id: int, user: User):
    return user_service.update_user(id, user)

@router.delete("/users/{id}")
def delete_user(id: int):
    return user_service.delete_user(id)