from database.database import enrollments, users, courses

def create_enrollment(enrollment):

    user = None
    course = None

    for u in users:
        if u["id"] == enrollment.user_id:
            user = u

    for c in courses:
        if c["id"] == enrollment.course_id:
            course = c

    if user is None or course is None:
        return {"success": False, "message": "User or Course not found"}

    for e in enrollments:
        if e["user_id"] == enrollment.user_id and e["course_id"] == enrollment.course_id:
            return {"success": False, "message": "Enrollment already exists"}

    new_enrollment = {
        "id": len(enrollments) + 1,
        "user_id": enrollment.user_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {"success": True, "data": new_enrollment}

def get_user_courses(user_id):

    user = None

    for u in users:
        if u["id"] == user_id:
            user = u

    if user is None:
        return {"success": False, "message": "User not found"}

    user_courses = []

    for e in enrollments:
        if e["user_id"] == user_id:
            for c in courses:
                if c["id"] == e["course_id"]:
                    user_courses.append(c)

    return {
        "success": True,
        "data": {
            "user": user,
            "courses": user_courses
        }
    }