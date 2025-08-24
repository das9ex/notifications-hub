import requests
from config import SLACK_WEBHOOK_URL

def send_slack(message):
    if not SLACK_WEBHOOK_URL:
        print(f"[MOCK SLACK] {message}")
        return
    payload = {"text": message}
    resp = requests.post(SLACK_WEBHOOK_URL, json=payload)
    resp.raise_for_status()
