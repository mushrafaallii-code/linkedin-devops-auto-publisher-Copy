
import json
import os
import hashlib
from datetime import datetime
from zoneinfo import ZoneInfo

STATE_FILE = "/var/lib/jenkins/linkedin-state/published.json"


def get_today():
    return datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).strftime("%Y-%m-%d")


def get_post_hash(content):
    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()


def already_published(content):
    if not os.path.exists(STATE_FILE):
        return False

    with open(STATE_FILE, "r") as file:
        history = json.load(file)

    today = get_today()
    post_hash = get_post_hash(content)

    return any(
        item["date"] == today
        and item["hash"] == post_hash
        for item in history
    )


def save_published(content, post_id):
    history = []

    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as file:
            history = json.load(file)

    history.append({
        "date": get_today(),
        "hash": get_post_hash(content),
        "post_id": post_id,
        "published_at": datetime.now(
            ZoneInfo("Asia/Kolkata")
        ).isoformat()
    })

    temp_file = STATE_FILE + ".tmp"

    with open(temp_file, "w") as file:
        json.dump(history, file, indent=4)

    os.replace(temp_file, STATE_FILE)
