from database.database import users

def create_user(user):
    for u in users:
        if u["email"] == user.email:
            return {"success": False, "message": "Email already exists"}

    new_user = {
        "id": len(users) + 1,
        "name": user.name,
        "email": user.email
    }

    users.append(new_user)

    return {"success": True, "data": new_user}

def get_users():
    return users

def get_user(id):
    for u in users:
        if u["id"] == id:
            return u
    return None

def update_user(id, user):
    for u in users:
        if u["id"] == id:
            u["name"] = user.name
            u["email"] = user.email
            return u
    return None

def delete_user(id):
    for u in users:
        if u["id"] == id:
            users.remove(u)
            return True
    return False