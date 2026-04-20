def user_sch(user) -> dict:
    if not user:
        return None
    return {
        "name": user[0],
        "lastname": user[1],
        "email": user[2],
        "description": user[3],
        "course": user[4],
        "year": user[5],
        "direction": user[6],
        "zipcode": user[7],
        "password": user[8],
    }

def users_sch(users) -> list:
    return [user_sch(user) for user in users]