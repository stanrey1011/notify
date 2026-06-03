# ── FUTURE: Twilio SMS ────────────────────────────────────────────────────────
# Uncomment and add TWILIO_* vars to .env to switch back to Twilio.
# Requires: pip install twilio
#
# import os
# from twilio.rest import Client
# from twilio.request_validator import RequestValidator
# from fastapi import Request
#
#
# def _client() -> Client:
#     return Client(os.environ["TWILIO_ACCOUNT_SID"], os.environ["TWILIO_AUTH_TOKEN"])
#
#
# def send_sms(message: str) -> None:
#     _client().messages.create(
#         body=message,
#         from_=os.environ["TWILIO_FROM"],
#         to=os.environ["TWILIO_TO"],
#     )
#
#
# def validate_webhook(request: Request, params: dict) -> bool:
#     token = os.getenv("TWILIO_AUTH_TOKEN", "")
#     if not token:
#         return True
#     validator = RequestValidator(token)
#     signature = request.headers.get("X-Twilio-Signature", "")
#     return validator.validate(str(request.url), params, signature)
