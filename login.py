def login(user):
    if not user:
        return "Invalid user"
    return f"Welcome {user}"