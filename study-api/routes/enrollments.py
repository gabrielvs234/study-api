from fastapi import APIRouter
from models.enrollment import Enrollment
from services import enrollment_service

router = APIRouter()

@router.post("/enrollments")
def create_enrollment(enrollment: Enrollment):
    return enrollment_service.create_enrollment(enrollment)

@router.get("/users/{id}/courses")
def get_user_courses(id: int):
    return enrollment_service.get_user_courses(id)