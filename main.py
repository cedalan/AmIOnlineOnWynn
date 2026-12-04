import requests
import time
import os
from dotenv import load_dotenv

load_dotenv(".env")

USERNAME = os.getenv("USERNAME")
PUSHOVER_KEY = os.getenv("PUSHOVER_KEY")
API_TOKEN = os.getenv("API_TOKEN")
BASE_URL = os.getenv("BASE_URL")
PUSHOVER_API_URL = os.getenv("PUSHOVER_API_URL")
REQUEST_RATE_PER_MIN = int(os.getenv("REQUEST_RATE_PER_MIN"))

def get_online_status(username: str) -> tuple[bool, str | None]:
    """
    Returns player online status.

    Returns:
    --------
    online, server
    """
    is_online = False
    server = None

    url = BASE_URL + username

    response = requests.get(url)
    response.raise_for_status()

    try:
        response_json = response.json()

        is_online = response_json["online"]
        server = response_json["server"]

        return is_online, server

    except:
        return False, None

def send_notification(title: str, message: str) -> bool:
    """
    Sends a notification using pushover.

    Returns:
    --------
    was_sent: True if send was successful, False if not
    """
    if not PUSHOVER_KEY or not API_TOKEN:
        raise ValueError("Missing Pushover credentials! Make sure both your pushover key and api token exists in .env")

    payload = {
        "token": API_TOKEN,
        "user": PUSHOVER_KEY,
        "title": title,
        "message": message
    }

    response = requests.post(PUSHOVER_API_URL, data=payload)

    if response.status_code != 200:
        print(f"Failed to send notification! Reponse: {response.text}")
    else:
        print("Notification sent successfully!")

was_online = None

while True:
    is_online, server = get_online_status(username=USERNAME)

    print(f"Is {USERNAME} online: {is_online}")

    if was_online == False and is_online:
        was_online = True
        title = "You are out of queue!"
        msg = f"You are done queueing. You are logged on to server {server}"

        send_notification(title, msg)

    was_online = is_online

    time.sleep(60 / REQUEST_RATE_PER_MIN)