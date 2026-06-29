import json
from datetime import datetime

LOG_FILE = "logs.json"


def log_interaction(user, intent, response):
    log = {
        "time": str(datetime.now()),
        "user": user,
        "intent": intent,
        "response": response
    }

    try:
        with open(LOG_FILE, "a") as f:
            f.write(json.dumps(log) + "\n")
    except:
        pass