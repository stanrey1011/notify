# notify

Lightweight SMS notification router for self-hosted homelab services.

Exposes a single `/send` HTTP endpoint — internal services POST a message and app name, and notify handles routing to the right recipients via the [Android SMS Gateway](https://sms-gate.app/).

## Features

- **Per-app routing** — different recipient lists per calling app
- **Dual-account** — route to a home phone (A) or personal phone (B) per app
- **Inbound command routing** — receive SMS commands and route to registered handlers
- **Zero external dependencies** — uses your own Android phone as the SMS gateway

## Usage

```bash
# Send a notification
curl -X POST http://notify:8600/send \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!", "app": "myapp"}'
```

## Setup

1. Install [SMS Gateway for Android](https://sms-gate.app/) on your phone
2. Copy `.env.example` to `.env` and fill in your gateway URL and credentials
3. `docker compose up -d`

## Adding Inbound Commands

Register handlers in `app/router.py`:

```python
@register("myapp")
def myapp_handler(cmd: str) -> str:
    return f"Got command: {cmd}"
```

## Environment Variables

See `.env.example` for all options.

## License

MIT
