"""
Inbound SMS command router.

To add a new app's commands, register a handler below:

    @register("stonks")
    def stonks_handler(cmd: str) -> str:
        resp = requests.post("http://stonks-app/sms", json={"cmd": cmd}, timeout=10)
        return resp.text

Incoming messages can be prefixed with the app name ("stonks alert") or bare ("alert").
The router tries the prefixed app first, then falls back to the default handler.
"""

HELP_TEXT = "Commands: HELP  |  More coming soon."

_handlers: dict = {}


def register(prefix: str):
    def decorator(fn):
        _handlers[prefix.lower()] = fn
        return fn
    return decorator


def route_command(body: str, from_number: str) -> str:
    text = body.strip()
    lower = text.lower()

    for prefix, handler in _handlers.items():
        if lower.startswith(prefix + " ") or lower == prefix:
            cmd = text[len(prefix):].strip()
            return handler(cmd)

    if lower in ("help", "?"):
        return HELP_TEXT

    return None
