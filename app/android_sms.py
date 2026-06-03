import os
import requests


def send_sms(message: str, to: list[str], device_id: str | None = None,
             account_b: bool = False) -> None:
    url = os.environ["SMS_GW_URL"]
    if account_b and os.getenv("SMS_GW_USER_B"):
        user = os.environ["SMS_GW_USER_B"]
        pwd  = os.environ["SMS_GW_PASS_B"]
    else:
        user = os.environ["SMS_GW_USER"]
        pwd  = os.environ["SMS_GW_PASS"]

    body: dict = {"phoneNumbers": to, "textMessage": {"text": message}}
    if device_id:
        body["deviceId"] = device_id

    resp = requests.post(
        f"{url}/api/3rdparty/v1/messages",
        json=body,
        auth=(user, pwd),
        timeout=10,
    )
    resp.raise_for_status()
