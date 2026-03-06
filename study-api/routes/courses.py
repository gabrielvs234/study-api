from fastapi import APIRouter
from models.course import Course
from services import course_service

router = APIRouter()

@router.post("/courses")
def create_course(course: Course):
    return course_service.create_course(course)

@router.get("/courses")
def get_courses():
    return course_service.get_courses()