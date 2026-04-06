import json
import os

FILE_PATH = "data/users.json"


def load_users():
    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w") as f:
            json.dump([], f)
        return []

    try:
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except:
        return []


def save_users(users):
    with open(FILE_PATH, "w") as f:
        json.dump(users, f, indent=4)


def create_user(name, level, learning_style):
    users = load_users()

    user = {
        "id": len(users) + 1,
        "name": name.strip(),
        "level": level,
        "learning_style": learning_style
    }

    users.append(user)
    save_users(users)

    return user


def get_user(name):
    users = load_users()

    for user in users:
        if user["name"].strip().lower() == name.strip().lower():
            return user

    return None