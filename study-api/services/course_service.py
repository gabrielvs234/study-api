from database.database import courses

def create_course(course):
    new_course = {
        "id": len(courses) + 1,
        "title": course.title,
        "description": course.description,
        "workload": course.workload
    }

    courses.append(new_course)

    return new_course

def get_courses():
    return courses