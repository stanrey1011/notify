# ── Future: Matrix notifications ──────────────────────────────────────────────
# Replace or supplement Twilio by implementing send() here and wiring it into
# main.py alongside (or instead of) send_sms().
#
# Requirements: just `requests` — no extra SDK needed for simple room messages.
# Add to .env:
#   MATRIX_HOMESERVER=https://matrix.stanrey.com
#   MATRIX_ROOM_ID=!yourroom:stanrey.com
#   MATRIX_ACCESS_TOKEN=syt_...
#
# import os
# import requests
#
# def send(message: str) -> None:
#     homeserver = os.getenv("MATRIX_HOMESERVER")
#     room_id    = os.getenv("MATRIX_ROOM_ID")
#     token      = os.getenv("MATRIX_ACCESS_TOKEN")
#     if not all([homeserver, room_id, token]):
#         return
#     url = f"{homeserver}/_matrix/client/v3/rooms/{room_id}/send/m.room.message"
#     requests.post(
#         url,
#         json={"msgtype": "m.text", "body": message},
#         headers={"Authorization": f"Bearer {token}"},
#         timeout=10,
#     )
#
# For two-way (inbound from Matrix), use a /matrix/inbound webhook endpoint
# and route through the same router.py as Twilio inbound.
