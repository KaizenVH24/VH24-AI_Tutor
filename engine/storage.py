import json
import os

FILE_PATH = "data/results.json"


def load_results():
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


def save_results(results):
    with open(FILE_PATH, "w") as f:
        json.dump(results, f, indent=4)


def add_result(user_name, topic, score, total):
    results = load_results()

    entry = {
        "user": user_name.strip(),
        "topic": topic.strip(),
        "score": score,
        "total": total
    }

    results.append(entry)
    save_results(results)