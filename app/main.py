import logging
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

from app.android_sms import send_sms
from app.router import route_command

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

app = FastAPI(title="notify")

# ── routing ───────────────────────────────────────────────────────────────────
# Recipients:  SMS_TO_<APP>=+1...,+1...   (comma-separated; falls back to SMS_GATEWAY_TO)
# Account:     SMS_ACCOUNT_<APP>=B        (use personal phone; default is A = home phone)
# Device:      SMS_DEVICE_<APP>=<id>      (optional; gateway picks if omitted)

_DEFAULT_TO = [n.strip() for n in os.getenv("SMS_GATEWAY_TO", "").split(",") if n.strip()]


def _recipients(app_name: str) -> list[str]:
    val = os.getenv(f"SMS_{app_name.upper()}", "")
    if val.strip():
        return [n.strip() for n in val.split(",") if n.strip()]
    return _DEFAULT_TO


def _account_b(app_name: str) -> bool:
    return os.getenv(f"SMS_ACCOUNT_{app_name.upper()}", "A").upper() == "B"


def _device(app_name: str) -> str | None:
    val = os.getenv(f"SMS_DEVICE_{app_name.upper()}", "").strip()
    return val or None


# ── endpoints ─────────────────────────────────────────────────────────────────

class SendRequest(BaseModel):
    message: str
    app: str = "notify"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/send")
def send(req: SendRequest):
    if not os.getenv("SMS_GW_URL"):
        raise HTTPException(status_code=503, detail="SMS gateway not configured")
    to      = _recipients(req.app)
    acct_b  = _account_b(req.app)
    device  = _device(req.app)
    if not to:
        raise HTTPException(status_code=503, detail="No recipients configured")
    line = "B" if acct_b else "A"
    try:
        log.info(f"[{req.app}] line={line} → {to}: {req.message[:80]}")
        send_sms(req.message, to, device, account_b=acct_b)
        return {"status": "sent"}
    except Exception as e:
        log.error(f"SMS send failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/sms/inbound")
async def sms_inbound(request: Request):
    data   = await request.json()
    body   = data.get("message", "")
    sender = data.get("phoneNumber", "")
    log.info(f"inbound SMS from {sender}: {body!r}")
    reply = route_command(body, sender)
    if reply:
        send_sms(reply, [sender])
    return {"status": "ok"}
