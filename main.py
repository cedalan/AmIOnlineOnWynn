import requests
import time
from dotenv import load_dotenv

def get_online_status(username: str) -> tuple[bool, str]:
    """
    Returns player online status.

    Returns:
    --------
    online, server
    """
    pass

def send_notification(message: str) -> bool:
    """
    Sends a notification using pushover.

    Returns:
    --------
    was_sent: True if send was successful, False if not
    """
    pass

url = "https://api.wynncraft.com/v3/player/ohoelias"

response = requests.get(url)

response_json = response.json()

online_status = response_json["online"]

print(online_status)