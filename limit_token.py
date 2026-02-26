import json
import os
import datetime

file = "token_usage.json"
limit = 1000


def _load():
    if not os.path.exists(file):
        return {}
    with open(file, "r") as f:
        return json.load(f)

def _save(data):
    with open(file, "w") as f:
        json.dump(data, f)

def check_tokens(tokens_used):
    today = str(datetime.date.today())
    data = _load()

    record = data.get("global", {"date": today, "tokens": 0})

    # reset if new day
    if record["date"] != today:
        record = {"date": today, "tokens": 0}

    tokens_used=int(tokens_used)
    # limit check
    if record["tokens"] + tokens_used > limit :
        return False

    record["tokens"] += tokens_used
    data["global"] = record
    _save(data)

    return True
